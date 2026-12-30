# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_call_2351____a6899171cb = False
def fn_chunk_react_mjs_t2p_call_2351____a6899171cb(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_2351____a6899171cb"
    global _linked_fn_chunk_react_mjs_t2p_call_2351____a6899171cb, unit_448534836553
    if not _linked_fn_chunk_react_mjs_t2p_call_2351____a6899171cb:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        _linked_fn_chunk_react_mjs_t2p_call_2351____a6899171cb = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l62_b3013a9588_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l60_9f8a8b22eb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l61_2f58a2b6a6_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_2351____64efed7b81(state, value_6, value_8, value_10, value_12)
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

_linked_fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3 = False
def fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, local_t2p_l126_a538c967b7_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3"
    global _linked_fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3, unit_c5fed1039dd5, unit_c6ab4ad0ba78
    if not _linked_fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        _linked_fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3 = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, local_t2p_l126_a538c967b7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l126_a538c967b7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l123_b768544202_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l124_90f030d837_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l125_dfc203f750_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l126_a538c967b7_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l126_a538c967b7_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_fn_3083____536c310b54(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7 = False
def fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7(state, local_t2p_l178_3fae759af4_0, local_t2p_l179_3f91bb9e57_1, local_t2p_l180_1b5db7117d_2, local_t2p_l181_d33c509333_3, local_t2p_l182_cadb927072_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7"
    global _linked_fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7, unit_c5fed1039dd5, unit_e7882a700f67
    if not _linked_fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_8 as unit_e7882a700f67
        _linked_fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7 = True
    with state._heap.frame(state, (local_t2p_l178_3fae759af4_0, local_t2p_l179_3f91bb9e57_1, local_t2p_l180_1b5db7117d_2, local_t2p_l181_d33c509333_3, local_t2p_l182_cadb927072_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l178_3fae759af4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l182_cadb927072_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l179_3f91bb9e57_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l180_1b5db7117d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l181_d33c509333_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l182_cadb927072_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l182_cadb927072_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_e7882a700f67.fn_chunk_react_mjs_t2p_fn_3480____da9501ca76(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_fn_3627____63483f06ec = False
def fn_chunk_react_mjs_t2p_fn_3627____63483f06ec(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3, local_t2p_l223_5ab93ccfa9_4, local_t2p_l224_cf6aece5de_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3627____63483f06ec"
    global _linked_fn_chunk_react_mjs_t2p_fn_3627____63483f06ec, unit_232313f05355, unit_448534836553, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_3627____63483f06ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_3627____63483f06ec = True
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3, local_t2p_l223_5ab93ccfa9_4, local_t2p_l224_cf6aece5de_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l224_cf6aece5de_5.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("status")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l225_a8efe57cb0_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l226_6c9e9c148d_11 = 3
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_13 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l226_6c9e9c148d_11
                                    value_16 = value_15 == 3
                                    value_17 = value_16
                                    if value_16:
                                        value_18 = local_t2p_l225_a8efe57cb0_10
                                        value_19 = "fulfilled"
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _storage._equal_e18b50ad06c684(value_18, value_20)
                                        value_17 = value_21
                                    if value_17:
                                        def value_22():
                                            nonlocal local_t2p_l226_6c9e9c148d_11
                                            try:
                                                local_t2p_l226_6c9e9c148d_11 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_22()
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
                                    value_23 = local_t2p_l226_6c9e9c148d_11
                                    value_24 = value_23 == 3
                                    value_25 = value_24
                                    if value_24:
                                        value_26 = local_t2p_l225_a8efe57cb0_10
                                        value_27 = "rejected"
                                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _storage._equal_e18b50ad06c684(value_26, value_28)
                                        value_25 = value_29
                                    if value_25:
                                        def value_30():
                                            nonlocal local_t2p_l226_6c9e9c148d_11
                                            try:
                                                local_t2p_l226_6c9e9c148d_11 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_30()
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
                                    value_31 = local_t2p_l226_6c9e9c148d_11
                                    value_32 = value_31 == 3
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l226_6c9e9c148d_11
                                            try:
                                                local_t2p_l226_6c9e9c148d_11 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_33()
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
                                    value_34 = local_t2p_l226_6c9e9c148d_11
                                    value_35 = value_34 <= 0
                                    if value_35:
                                        def value_36():
                                            nonlocal local_t2p_l226_6c9e9c148d_11
                                            _stmt_stack.append([])
                                            try:
                                                value_37 = local_t2p_l224_cf6aece5de_5.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _Cell("value")
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                                                _stmt_stack[-1].append(value_40)
                                                raise _Return(value_40)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_36()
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
                                    value_41 = local_t2p_l226_6c9e9c148d_11
                                    value_42 = value_41 <= 1
                                    if value_42:
                                        def value_43():
                                            nonlocal local_t2p_l226_6c9e9c148d_11
                                            _stmt_stack.append([])
                                            try:
                                                value_44 = local_t2p_l224_cf6aece5de_5.get()
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell("reason")
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                                                _stmt_stack[-1].append(value_47)
                                                raise _Thrown("_exception_e18b50ad06c684", value_47, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_43()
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
                                    value_48 = local_t2p_l226_6c9e9c148d_11
                                    value_49 = value_48 <= 2
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l226_6c9e9c148d_11
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_51 = "string"
                                                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                                                _stmt_stack[-1].append(value_52)
                                                                value_53 = _Cell(value_52)
                                                                _stmt_stack[-1].append(value_53)
                                                                value_54 = local_t2p_l224_cf6aece5de_5.get()
                                                                _stmt_stack[-1].append(value_54)
                                                                value_55 = _Cell(value_54)
                                                                _stmt_stack[-1].append(value_55)
                                                                value_56 = _Cell("status")
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = _Cell(value_57)
                                                                _stmt_stack[-1].append(value_58)
                                                                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_58)
                                                                value_60 = value_59
                                                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                                                _stmt_stack[-1].append(value_61)
                                                                value_62 = _Cell(value_61)
                                                                _stmt_stack[-1].append(value_62)
                                                                value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_53, value_62)
                                                                value_64 = value_63
                                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = _Cell(value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                                                                if value_67:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_69 = local_t2p_l224_cf6aece5de_5.get()
                                                                            local_t2p_l227_2d4d13c241_69 = value_69
                                                                            _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_69)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_71 = local_t2p_l227_2d4d13c241_69
                                                                            value_72 = _Cell(value_71)
                                                                            _stmt_stack[-1].append(value_72)
                                                                            value_73 = "then"
                                                                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                                                            _stmt_stack[-1].append(value_74)
                                                                            value_75 = _Cell(value_74)
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_72, value_75)
                                                                            _stmt_stack[-1].append(value_76)
                                                                            local_t2p_l228_6a7fb1bc94_76 = value_76
                                                                            _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_76)
                                                                        with _roots.heap.statement_context:
                                                                            value_78 = local_t2p_l227_2d4d13c241_69
                                                                            value_79 = _Cell(value_78)
                                                                            _stmt_stack[-1].append(value_79)
                                                                            value_80 = local_t2p_l228_6a7fb1bc94_76
                                                                            value_81 = _Cell(value_80)
                                                                            _stmt_stack[-1].append(value_81)
                                                                            value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_79, value_81)
                                                                            _stmt_stack[-1].append(value_82)
                                                                            local_t2p_l229_5aaa784563_82 = value_82
                                                                            _roots.scopes[-1].append(local_t2p_l229_5aaa784563_82)
                                                                        value_84 = local_t2p_l229_5aaa784563_82
                                                                        value_85 = _Cell(value_84)
                                                                        _stmt_stack[-1].append(value_85)
                                                                        value_86 = local_t2p_l227_2d4d13c241_69
                                                                        value_87 = _Cell(value_86)
                                                                        _stmt_stack[-1].append(value_87)
                                                                        value_88 = local_t2p_l228_6a7fb1bc94_76
                                                                        value_89 = _Cell(value_88)
                                                                        _stmt_stack[-1].append(value_89)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_90 = local_t2p_l219_02df5149c4_0.get()
                                                                                _stmt_stack[-1].append(value_90)
                                                                                value_91 = _Cell(value_90)
                                                                                _stmt_stack[-1].append(value_91)
                                                                                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                                                                                _stmt_stack[-1].append(value_92)
                                                                                value_93 = _Cell(value_92)
                                                                                _stmt_stack[-1].append(value_93)
                                                                                value_94 = local_t2p_l219_02df5149c4_0.get()
                                                                                _stmt_stack[-1].append(value_94)
                                                                                value_95 = _Cell(value_94)
                                                                                _stmt_stack[-1].append(value_95)
                                                                                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                                                                                _stmt_stack[-1].append(value_96)
                                                                                value_97 = _Cell(value_96)
                                                                                _stmt_stack[-1].append(value_97)
                                                                                value_98 = _roots.keep(_Vector([value_93, value_97], 2))
                                                                                local_t2p_l230_8e22a7c75d_98 = _roots.bind(_Cell(value_98))
                                                                            value_100 = _roots.keep(local_t2p_l230_8e22a7c75d_98)
                                                                            value_101 = value_100
                                                                        value_102 = _Cell(value_101)
                                                                        _stmt_stack[-1].append(value_102)
                                                                        value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_85, value_87, value_89, value_102)
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = value_103
                                                                    value_68 = value_104
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_105 = local_t2p_l224_cf6aece5de_5.get()
                                                                                    local_t2p_l231_a364d5672e_105 = value_105
                                                                                    _roots.scopes[-1].append(local_t2p_l231_a364d5672e_105)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                try:
                                                                                    value_107 = "status"
                                                                                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                                                                    local_t2p_l232_30d45adcf1_108 = value_108
                                                                                    _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_108)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_110 = "pending"
                                                                                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                                                                                        local_t2p_l233_e0ea624ee3_111 = value_111
                                                                                        _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_111)
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_113 = local_t2p_l231_a364d5672e_105
                                                                                        value_114 = _Cell(value_113)
                                                                                        _stmt_stack[-1].append(value_114)
                                                                                        value_115 = local_t2p_l232_30d45adcf1_108
                                                                                        value_116 = _Cell(value_115)
                                                                                        _stmt_stack[-1].append(value_116)
                                                                                        value_117 = local_t2p_l233_e0ea624ee3_111
                                                                                        value_118 = _Cell(value_117)
                                                                                        _stmt_stack[-1].append(value_118)
                                                                                        value_119 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_119)
                                                                                        value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_114, value_116, value_118, value_119)
                                                                                    value_121 = local_t2p_l233_e0ea624ee3_111
                                                                                    value_122 = value_121
                                                                                value_123 = _roots.keep(value_122)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_124 = local_t2p_l224_cf6aece5de_5.get()
                                                                                local_t2p_l234_99f8724dff_124 = value_124
                                                                                _roots.scopes[-1].append(local_t2p_l234_99f8724dff_124)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_126 = local_t2p_l234_99f8724dff_124
                                                                                value_127 = _Cell(value_126)
                                                                                _stmt_stack[-1].append(value_127)
                                                                                value_128 = "then"
                                                                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                                                                                _stmt_stack[-1].append(value_129)
                                                                                value_130 = _Cell(value_129)
                                                                                _stmt_stack[-1].append(value_130)
                                                                                value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_127, value_130)
                                                                                _stmt_stack[-1].append(value_131)
                                                                                local_t2p_l235_26c22d455c_131 = value_131
                                                                                _roots.scopes[-1].append(local_t2p_l235_26c22d455c_131)
                                                                            with _roots.heap.statement_context:
                                                                                value_133 = local_t2p_l234_99f8724dff_124
                                                                                value_134 = _Cell(value_133)
                                                                                _stmt_stack[-1].append(value_134)
                                                                                value_135 = local_t2p_l235_26c22d455c_131
                                                                                value_136 = _Cell(value_135)
                                                                                _stmt_stack[-1].append(value_136)
                                                                                value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_134, value_136)
                                                                                _stmt_stack[-1].append(value_137)
                                                                                local_t2p_l236_fe30b3e5b5_137 = value_137
                                                                                _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_137)
                                                                            value_139 = local_t2p_l236_fe30b3e5b5_137
                                                                            value_140 = _Cell(value_139)
                                                                            _stmt_stack[-1].append(value_140)
                                                                            value_141 = local_t2p_l234_99f8724dff_124
                                                                            value_142 = _Cell(value_141)
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = local_t2p_l235_26c22d455c_131
                                                                            value_144 = _Cell(value_143)
                                                                            _stmt_stack[-1].append(value_144)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_145 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_145)
                                                                                    value_146 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_146)
                                                                                    value_147 = _Cell("function(fulfilledValue){`pending`===thenable.status&&(thenable.status=`fulfilled`,thenable.value=fulfilledValue)}")
                                                                                    _stmt_stack[-1].append(value_147)
                                                                                    value_148 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_148)
                                                                                    value_149 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_149)
                                                                                    value_150 = local_t2p_l224_cf6aece5de_5.get()
                                                                                    _stmt_stack[-1].append(value_150)
                                                                                    value_151 = _Cell(value_150)
                                                                                    _stmt_stack[-1].append(value_151)
                                                                                    def value_152(capture0):
                                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                                            return unit_448534836553.fn_chunk_react_mjs_t2p_call_3876____b10d99e39e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                        def clone():
                                                                                            value_153 = capture0.get()
                                                                                            value_154 = _storage._copy_e18b50ad06c684(value_153, True)
                                                                                            value_155 = _Cell(value_154)
                                                                                            return value_152(value_155)
                                                                                        return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_3876____b10d99e39e, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_3876____b10d99e39e), (state, capture0,))
                                                                                    value_156 = _roots.keep(value_152(value_151))
                                                                                    value_157 = _Cell(value_156)
                                                                                    _stmt_stack[-1].append(value_157)
                                                                                    value_158 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_145, value_146, value_147, value_148, value_149, value_157)
                                                                                    _stmt_stack[-1].append(value_158)
                                                                                    value_159 = _Cell(value_158)
                                                                                    _stmt_stack[-1].append(value_159)
                                                                                    value_160 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_160)
                                                                                    value_161 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_161)
                                                                                    value_162 = _Cell("function(error){`pending`===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)}")
                                                                                    _stmt_stack[-1].append(value_162)
                                                                                    value_163 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_163)
                                                                                    value_164 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_164)
                                                                                    value_165 = local_t2p_l224_cf6aece5de_5.get()
                                                                                    _stmt_stack[-1].append(value_165)
                                                                                    value_166 = _Cell(value_165)
                                                                                    _stmt_stack[-1].append(value_166)
                                                                                    def value_167(capture0):
                                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                                            return unit_448534836553.fn_chunk_react_mjs_t2p_call_3991____3947719f5e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                        def clone():
                                                                                            value_168 = capture0.get()
                                                                                            value_169 = _storage._copy_e18b50ad06c684(value_168, True)
                                                                                            value_170 = _Cell(value_169)
                                                                                            return value_167(value_170)
                                                                                        return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_3991____3947719f5e, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_3991____3947719f5e), (state, capture0,))
                                                                                    value_171 = _roots.keep(value_167(value_166))
                                                                                    value_172 = _Cell(value_171)
                                                                                    _stmt_stack[-1].append(value_172)
                                                                                    value_173 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_160, value_161, value_162, value_163, value_164, value_172)
                                                                                    _stmt_stack[-1].append(value_173)
                                                                                    value_174 = _Cell(value_173)
                                                                                    _stmt_stack[-1].append(value_174)
                                                                                    value_175 = _roots.keep(_Vector([value_159, value_174], 2))
                                                                                    local_t2p_l237_c486ecb3d7_175 = _roots.bind(_Cell(value_175))
                                                                                value_177 = _roots.keep(local_t2p_l237_c486ecb3d7_175)
                                                                                value_178 = value_177
                                                                            value_179 = _Cell(value_178)
                                                                            _stmt_stack[-1].append(value_179)
                                                                            value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_140, value_142, value_144, value_179)
                                                                            _stmt_stack[-1].append(value_180)
                                                                            value_181 = value_180
                                                                        value_182 = _roots.keep(value_181)
                                                                    value_68 = value_182
                                                            value_183 = local_t2p_l224_cf6aece5de_5.get()
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = _Cell(value_183)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = _Cell("status")
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_184, value_185)
                                                            _stmt_stack[-1].append(value_186)
                                                            value_187 = value_186
                                                        local_t2p_l238_82cc8a8f4f_187 = value_187
                                                        _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_187)
                                                    try:
                                                        local_t2p_l239_4a1fc9c484_188 = 2
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_190 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_192 = local_t2p_l239_4a1fc9c484_188
                                                                    value_193 = value_192 == 2
                                                                    value_194 = value_193
                                                                    if value_193:
                                                                        value_195 = local_t2p_l238_82cc8a8f4f_187
                                                                        value_196 = "fulfilled"
                                                                        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = _storage._equal_e18b50ad06c684(value_195, value_197)
                                                                        value_194 = value_198
                                                                    if value_194:
                                                                        try:
                                                                            local_t2p_l239_4a1fc9c484_188 = 0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_199 = local_t2p_l239_4a1fc9c484_188
                                                                    value_200 = value_199 == 2
                                                                    value_201 = value_200
                                                                    if value_200:
                                                                        value_202 = local_t2p_l238_82cc8a8f4f_187
                                                                        value_203 = "rejected"
                                                                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                                                        _stmt_stack[-1].append(value_204)
                                                                        value_205 = _storage._equal_e18b50ad06c684(value_202, value_204)
                                                                        value_201 = value_205
                                                                    if value_201:
                                                                        try:
                                                                            local_t2p_l239_4a1fc9c484_188 = 1
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_206 = local_t2p_l239_4a1fc9c484_188
                                                                    value_207 = value_206 <= 0
                                                                    if value_207:
                                                                        with _roots.heap.statement_context:
                                                                            value_208 = local_t2p_l224_cf6aece5de_5.get()
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = _Cell(value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_209, value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            raise _Return(value_211)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_212 = local_t2p_l239_4a1fc9c484_188
                                                                    value_213 = value_212 <= 1
                                                                    if value_213:
                                                                        with _roots.heap.statement_context:
                                                                            value_214 = local_t2p_l224_cf6aece5de_5.get()
                                                                            _stmt_stack[-1].append(value_214)
                                                                            value_215 = _Cell(value_214)
                                                                            _stmt_stack[-1].append(value_215)
                                                                            value_216 = _Cell("reason")
                                                                            _stmt_stack[-1].append(value_216)
                                                                            value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_215, value_216)
                                                                            _stmt_stack[-1].append(value_217)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_217, True)
                                                                    else:
                                                                        pass
                                                            except _Thrown as value_191:
                                                                if value_191.type_key == "_exception_acd1f9b4417856":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l240_b2de68daa3_217 = _roots.bind(_Cell(value_191.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_191:
                                                            value_190 = value_191
                                                        if not isinstance(value_190, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_190):
                                                                    pass
                                                            except BaseException as value_191:
                                                                value_190 = value_191
                                                        if value_190 is not None:
                                                            raise value_190
                                        value_50()
                                    else:
                                        pass
                            except _Thrown as value_14:
                                if value_14.type_key == "_exception_5be2cea38c4e3b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l241_ea025e53d8_218 = _roots.bind(_Cell(value_14.value))
                                else:
                                    raise
                        except BaseException as value_14:
                            value_13 = value_14
                        if not isinstance(value_13, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_13):
                                    pass
                            except BaseException as value_14:
                                value_13 = value_14
                        if value_13 is not None:
                            raise value_13
            _stmt_stack.append([])
            try:
                value_220 = local_t2p_l224_cf6aece5de_5.get()
                _stmt_stack[-1].append(value_220)
                raise _Thrown("_exception_e18b50ad06c684", value_220, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_221)
                raise _Return(value_221)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_fn_7667____71654b53a7 = False
def fn_chunk_react_mjs_t2p_fn_7667____71654b53a7(state, local_t2p_l497_ae6655a79d_0, local_t2p_l498_469f77a78e_1, local_t2p_l499_e1383f4d52_2, local_t2p_l500_93817ce5d7_3, local_t2p_l501_1fb8749e80_4, local_t2p_l502_99e128b1e4_5, local_t2p_l503_ed16e6bea3_6, local_t2p_l504_6040cb87d3_7):
    "Generated function: fn_chunk_react_mjs_t2p_fn_7667____71654b53a7"
    global _linked_fn_chunk_react_mjs_t2p_fn_7667____71654b53a7, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_7667____71654b53a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_7667____71654b53a7 = True
    with state._heap.frame(state, (local_t2p_l497_ae6655a79d_0, local_t2p_l498_469f77a78e_1, local_t2p_l499_e1383f4d52_2, local_t2p_l500_93817ce5d7_3, local_t2p_l501_1fb8749e80_4, local_t2p_l502_99e128b1e4_5, local_t2p_l503_ed16e6bea3_6, local_t2p_l504_6040cb87d3_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("prevTransition")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l505_c54c4e8bce_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l505_c54c4e8bce_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("currentTransition")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l506_edb8dfdf9f_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l506_edb8dfdf9f_20.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("returnValue")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l507_974132fc1e_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l507_974132fc1e_29.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("onStartTransitionFinish")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l508_c00033ee7a_38 = value_38
                _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l508_c00033ee7a_38
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l505_c54c4e8bce_11.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l498_469f77a78e_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("T")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_46, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l506_edb8dfdf9f_20.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l509_30ff9f5cf5_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l509_30ff9f5cf5_57
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_56, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_63 = local_t2p_l506_edb8dfdf9f_20.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l510_f728cb540b_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l510_f728cb540b_65)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_67 = "types"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        local_t2p_l511_fda375da5f_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l511_fda375da5f_68)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l505_c54c4e8bce_11.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_71, value_75)
                            value_77 = not (value_76)
                            value_78 = value_77
                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_80)
                            if value_81:
                                value_83 = local_t2p_l505_c54c4e8bce_11.get()
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell("types")
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                                _stmt_stack[-1].append(value_88)
                                value_82 = value_88
                            else:
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_89)
                                value_82 = value_89
                            local_t2p_l512_06d1e42187_89 = value_82
                            _roots.scopes[-1].append(local_t2p_l512_06d1e42187_89)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l510_f728cb540b_65
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l511_fda375da5f_68
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l512_06d1e42187_89
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(True)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_92, value_94, value_96, value_97)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_99 = local_t2p_l512_06d1e42187_89
                        value_100 = value_99
                    value_101 = _roots.keep(value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_102 = local_t2p_l498_469f77a78e_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l513_e75f8ec5d5_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_104)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_106 = "T"
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                        local_t2p_l514_a1b60fd3d9_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_107)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l506_edb8dfdf9f_20.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                            _stmt_stack[-1].append(value_111)
                            local_t2p_l515_5a7553e71f_111 = value_111
                            _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l513_e75f8ec5d5_104
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l514_a1b60fd3d9_107
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l515_5a7553e71f_111
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(True)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_114, value_116, value_118, value_119)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_121 = local_t2p_l515_5a7553e71f_111
                        value_122 = value_121
                    value_123 = _roots.keep(value_122)
            except (_Return, _Thrown) as _stmt_error:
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
                value_124 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_126 = local_t2p_l507_974132fc1e_29.get()
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l504_6040cb87d3_7.get()
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            with _roots.heap.scope_context:
                                try:
                                    value_132 = _Vector([], 0)
                                    local_t2p_l516_ae30b01bc5_132 = _roots.bind(_Cell(value_132))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_134 = _roots.keep(local_t2p_l516_ae30b01bc5_132)
                                value_135 = value_134
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell("scope")
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(True)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_129, value_131, value_136, value_137, value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_127, value_140)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_142 = local_t2p_l508_c00033ee7a_38
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l498_469f77a78e_1.get()
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell("S")
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_143, value_150)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = local_t2p_l508_c00033ee7a_38
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_153, value_157)
                                    value_159 = not (value_158)
                                    value_160 = value_159
                                    value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_160,))
                                    _stmt_stack[-1].append(value_161)
                                    local_t2p_l517_0d317d136f_161 = value_161
                                    _roots.scopes[-1].append(local_t2p_l517_0d317d136f_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_163 = local_t2p_l517_0d317d136f_161
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_164)
                                if value_165:
                                    value_167 = local_t2p_l508_c00033ee7a_38
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_173 = local_t2p_l506_edb8dfdf9f_20.get()
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = _Cell(value_173)
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = local_t2p_l507_974132fc1e_29.get()
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = _Cell(value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = _Cell(value_179)
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = _roots.keep(_Vector([value_176, value_180], 2))
                                            local_t2p_l518_0660c091ee_181 = _roots.bind(_Cell(value_181))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_183 = _roots.keep(local_t2p_l518_0660c091ee_181)
                                        value_184 = value_183
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell("onStartTransitionFinish")
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell(True)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_170, value_172, value_185, value_186, value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_166 = value_188
                                else:
                                    value_189 = local_t2p_l517_0d317d136f_161
                                    value_166 = value_189
                                value_190 = _roots.keep(value_166)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_191 = "object"
                                    value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = local_t2p_l507_974132fc1e_29.get()
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_197)
                                    value_199 = value_198
                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_193, value_201)
                                    value_203 = value_202
                                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                                    _stmt_stack[-1].append(value_204)
                                    local_t2p_l519_8cffd8b1b1_204 = _roots.bind(_Cell(value_204))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    while True:
                                        try:
                                            value_206 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_206:
                                            break
                                        try:
                                            def value_207():
                                                with _roots.heap.statement_context:
                                                    value_208 = local_t2p_l519_8cffd8b1b1_204.get()
                                                    _stmt_stack[-1].append(value_208)
                                                    value_209 = _Cell(value_208)
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_209)
                                                    if value_210:
                                                        with _roots.heap.statement_context:
                                                            value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                            _stmt_stack[-1].append(value_211)
                                                            value_212 = _Cell(value_211)
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = local_t2p_l507_974132fc1e_29.get()
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = _Cell(value_213)
                                                            _stmt_stack[-1].append(value_214)
                                                            value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                                                            _stmt_stack[-1].append(value_215)
                                                            value_216 = _Cell(value_215)
                                                            _stmt_stack[-1].append(value_216)
                                                            value_217 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_212, value_216)
                                                            value_218 = not (value_217)
                                                            value_219 = value_218
                                                            value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_219,))
                                                            _stmt_stack[-1].append(value_220)
                                                            local_t2p_l519_8cffd8b1b1_204.value = value_220
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_221 = local_t2p_l519_8cffd8b1b1_204.get()
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_222)
                                                    if value_223:
                                                        with _roots.heap.statement_context:
                                                            value_224 = "function"
                                                            value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = local_t2p_l507_974132fc1e_29.get()
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = _Cell("then")
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_230, value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            value_233 = _Cell(value_232)
                                                            _stmt_stack[-1].append(value_233)
                                                            value_234 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_233)
                                                            value_235 = value_234
                                                            value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                                                            _stmt_stack[-1].append(value_236)
                                                            value_237 = _Cell(value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_226, value_237)
                                                            value_239 = value_238
                                                            value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_239,))
                                                            _stmt_stack[-1].append(value_240)
                                                            local_t2p_l519_8cffd8b1b1_204.value = value_240
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_241 = local_t2p_l519_8cffd8b1b1_204.get()
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = _Cell(value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_242)
                                                    if value_243:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_244 = local_t2p_l507_974132fc1e_29.get()
                                                                    _stmt_stack[-1].append(value_244)
                                                                    value_245 = _Cell(value_244)
                                                                    _stmt_stack[-1].append(value_245)
                                                                    value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245)
                                                                    _stmt_stack[-1].append(value_246)
                                                                    local_t2p_l520_24a0ed1c81_246 = value_246
                                                                    _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_246)
                                                                with _roots.heap.statement_context:
                                                                    value_248 = local_t2p_l520_24a0ed1c81_246
                                                                    value_249 = _Cell(value_248)
                                                                    _stmt_stack[-1].append(value_249)
                                                                    value_250 = "then"
                                                                    value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                                                    _stmt_stack[-1].append(value_251)
                                                                    value_252 = _Cell(value_251)
                                                                    _stmt_stack[-1].append(value_252)
                                                                    value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_249, value_252)
                                                                    _stmt_stack[-1].append(value_253)
                                                                    local_t2p_l521_fb7dbd9e24_253 = value_253
                                                                    _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_253)
                                                                with _roots.heap.statement_context:
                                                                    value_255 = local_t2p_l520_24a0ed1c81_246
                                                                    value_256 = _Cell(value_255)
                                                                    _stmt_stack[-1].append(value_256)
                                                                    value_257 = local_t2p_l521_fb7dbd9e24_253
                                                                    value_258 = _Cell(value_257)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_256, value_258)
                                                                    _stmt_stack[-1].append(value_259)
                                                                    local_t2p_l522_60f1e343f3_259 = value_259
                                                                    _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_259)
                                                                value_261 = local_t2p_l522_60f1e343f3_259
                                                                value_262 = _Cell(value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = local_t2p_l520_24a0ed1c81_246
                                                                value_264 = _Cell(value_263)
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = local_t2p_l521_fb7dbd9e24_253
                                                                value_266 = _Cell(value_265)
                                                                _stmt_stack[-1].append(value_266)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_267 = local_t2p_l497_ae6655a79d_0.get()
                                                                        _stmt_stack[-1].append(value_267)
                                                                        value_268 = _Cell(value_267)
                                                                        _stmt_stack[-1].append(value_268)
                                                                        value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268)
                                                                        _stmt_stack[-1].append(value_269)
                                                                        value_270 = _Cell(value_269)
                                                                        _stmt_stack[-1].append(value_270)
                                                                        value_271 = local_t2p_l499_e1383f4d52_2.get()
                                                                        _stmt_stack[-1].append(value_271)
                                                                        value_272 = _Cell(value_271)
                                                                        _stmt_stack[-1].append(value_272)
                                                                        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                                                        _stmt_stack[-1].append(value_273)
                                                                        value_274 = _Cell(value_273)
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = _roots.keep(_Vector([value_270, value_274], 2))
                                                                        local_t2p_l523_dc52ff6926_275 = _roots.bind(_Cell(value_275))
                                                                    value_277 = _roots.keep(local_t2p_l523_dc52ff6926_275)
                                                                    value_278 = value_277
                                                                value_279 = _Cell(value_278)
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_262, value_264, value_266, value_279)
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = value_280
                                                            local_t2p_l519_8cffd8b1b1_204.value = value_281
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
                                            value_207()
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
                                value_282 = local_t2p_l519_8cffd8b1b1_204.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = value_282
                    except _Thrown as value_125:
                        if value_125.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l524_fe15ee999e_283 = _roots.bind(_Cell(value_125.value))
                                _stmt_stack.append([])
                                try:
                                    value_285 = local_t2p_l499_e1383f4d52_2.get()
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = _Cell(value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = _Cell(value_287)
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell(value_289)
                                    _stmt_stack[-1].append(value_290)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_291 = local_t2p_l524_fe15ee999e_283.get()
                                            value_292 = _Cell(value_291)
                                            value_293 = _Vector([value_292], 1)
                                            local_t2p_l525_a3d70e171d_293 = _roots.bind(_Cell(value_293))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_295 = _roots.keep(local_t2p_l525_a3d70e171d_293)
                                        value_296 = value_295
                                    value_297 = _Cell(value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell("reportGlobalError")
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell(True)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_288, value_290, value_297, value_298, value_299)
                                    _stmt_stack[-1].append(value_300)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_125:
                    value_124 = value_125
                if not isinstance(value_124, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_124):
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_301():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = _Cell(value_302)
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = local_t2p_l505_c54c4e8bce_11.get()
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = _Cell(value_304)
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = _Cell(value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_303, value_307)
                                                    value_309 = not (value_308)
                                                    value_310 = value_309
                                                    value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_310,))
                                                    _stmt_stack[-1].append(value_311)
                                                    local_t2p_l526_573d1a5220_311 = _roots.bind(_Cell(value_311))
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    while True:
                                                        try:
                                                            value_313 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_313:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_314 = local_t2p_l526_573d1a5220_311.get()
                                                                _stmt_stack[-1].append(value_314)
                                                                value_315 = _Cell(value_314)
                                                                _stmt_stack[-1].append(value_315)
                                                                value_316 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_315)
                                                                if value_316:
                                                                    with _roots.heap.statement_context:
                                                                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_317)
                                                                        value_318 = _Cell(value_317)
                                                                        _stmt_stack[-1].append(value_318)
                                                                        value_319 = local_t2p_l506_edb8dfdf9f_20.get()
                                                                        _stmt_stack[-1].append(value_319)
                                                                        value_320 = _Cell(value_319)
                                                                        _stmt_stack[-1].append(value_320)
                                                                        value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                                                                        _stmt_stack[-1].append(value_321)
                                                                        value_322 = _Cell(value_321)
                                                                        _stmt_stack[-1].append(value_322)
                                                                        value_323 = _Cell("types")
                                                                        _stmt_stack[-1].append(value_323)
                                                                        value_324 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_322, value_323)
                                                                        _stmt_stack[-1].append(value_324)
                                                                        value_325 = _Cell(value_324)
                                                                        _stmt_stack[-1].append(value_325)
                                                                        value_326 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_318, value_325)
                                                                        value_327 = not (value_326)
                                                                        value_328 = value_327
                                                                        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_328,))
                                                                        _stmt_stack[-1].append(value_329)
                                                                        local_t2p_l526_573d1a5220_311.value = value_329
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_330 = local_t2p_l526_573d1a5220_311.get()
                                                                _stmt_stack[-1].append(value_330)
                                                                value_331 = _Cell(value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_331)
                                                                if value_332:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_333 = local_t2p_l505_c54c4e8bce_11.get()
                                                                                _stmt_stack[-1].append(value_333)
                                                                                value_334 = _Cell(value_333)
                                                                                _stmt_stack[-1].append(value_334)
                                                                                value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334)
                                                                                _stmt_stack[-1].append(value_335)
                                                                                local_t2p_l527_e0c5459c24_335 = value_335
                                                                                _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_335)
                                                                            try:
                                                                                value_337 = "types"
                                                                                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                                                                                local_t2p_l528_c499f3437c_338 = value_338
                                                                                _roots.scopes[-1].append(local_t2p_l528_c499f3437c_338)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_340 = local_t2p_l506_edb8dfdf9f_20.get()
                                                                                    _stmt_stack[-1].append(value_340)
                                                                                    value_341 = _Cell(value_340)
                                                                                    _stmt_stack[-1].append(value_341)
                                                                                    value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341)
                                                                                    _stmt_stack[-1].append(value_342)
                                                                                    value_343 = _Cell(value_342)
                                                                                    _stmt_stack[-1].append(value_343)
                                                                                    value_344 = _Cell("types")
                                                                                    _stmt_stack[-1].append(value_344)
                                                                                    value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_343, value_344)
                                                                                    _stmt_stack[-1].append(value_345)
                                                                                    local_t2p_l529_e1ecbfe862_345 = value_345
                                                                                    _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_345)
                                                                                with _roots.heap.statement_context:
                                                                                    value_347 = local_t2p_l527_e0c5459c24_335
                                                                                    value_348 = _Cell(value_347)
                                                                                    _stmt_stack[-1].append(value_348)
                                                                                    value_349 = local_t2p_l528_c499f3437c_338
                                                                                    value_350 = _Cell(value_349)
                                                                                    _stmt_stack[-1].append(value_350)
                                                                                    value_351 = local_t2p_l529_e1ecbfe862_345
                                                                                    value_352 = _Cell(value_351)
                                                                                    _stmt_stack[-1].append(value_352)
                                                                                    value_353 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_353)
                                                                                    value_354 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_348, value_350, value_352, value_353)
                                                                                value_355 = local_t2p_l529_e1ecbfe862_345
                                                                                value_356 = value_355
                                                                            value_357 = _roots.keep(value_356)
                                                                        local_t2p_l526_573d1a5220_311.value = value_357
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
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
                                                value_358 = local_t2p_l526_573d1a5220_311.get()
                                                _stmt_stack[-1].append(value_358)
                                                value_359 = value_358
                                            return value_359
                                        value_360 = _roots.keep(value_301())
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_361 = local_t2p_l498_469f77a78e_1.get()
                                            _stmt_stack[-1].append(value_361)
                                            value_362 = _Cell(value_361)
                                            _stmt_stack[-1].append(value_362)
                                            value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                                            _stmt_stack[-1].append(value_363)
                                            local_t2p_l530_ba9203539e_363 = _roots.bind(_Cell(value_363))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_365 = "T"
                                            value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_365,))
                                            local_t2p_l531_fc838e851f_366 = _roots.bind(_Cell(value_366))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_368():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_369 = local_t2p_l505_c54c4e8bce_11.get()
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                                    _stmt_stack[-1].append(value_371)
                                                    local_t2p_l532_691e756ac2_371 = value_371
                                                    _roots.scopes[-1].append(local_t2p_l532_691e756ac2_371)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_373 = local_t2p_l530_ba9203539e_363.get()
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = _Cell(value_373)
                                                    _stmt_stack[-1].append(value_374)
                                                    value_375 = local_t2p_l531_fc838e851f_366.get()
                                                    _stmt_stack[-1].append(value_375)
                                                    value_376 = _Cell(value_375)
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = local_t2p_l532_691e756ac2_371
                                                    value_378 = _Cell(value_377)
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = _Cell(True)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_374, value_376, value_378, value_379)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_381 = local_t2p_l532_691e756ac2_371
                                                value_382 = value_381
                                            return value_382
                                        value_383 = _roots.keep(value_368())
                                        value_384 = value_383
                                    value_385 = _roots.keep(value_384)
                    except BaseException as value_125:
                        value_124 = value_125
                if value_124 is not None:
                    raise value_124
            _stmt_stack.append([])
            try:
                value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_386)
                raise _Return(value_386)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_fn_9738____8880fc608a = False
def fn_chunk_react_mjs_t2p_fn_9738____8880fc608a(state, local_t2p_l787_046bc2e8f1_0, local_t2p_l788_cc7389185a_1, local_t2p_l789_b9b5eeef75_2, local_t2p_l790_c854a6275b_3, local_t2p_l791_77a3dcc44d_4):
    "Generated function: fn_chunk_react_mjs_t2p_fn_9738____8880fc608a"
    global _linked_fn_chunk_react_mjs_t2p_fn_9738____8880fc608a, unit_1cfbceb24bad, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_9738____8880fc608a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_9738____8880fc608a = True
    with state._heap.frame(state, (local_t2p_l787_046bc2e8f1_0, local_t2p_l788_cc7389185a_1, local_t2p_l789_b9b5eeef75_2, local_t2p_l790_c854a6275b_3, local_t2p_l791_77a3dcc44d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("function(){return fn.apply(null,arguments)}")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l791_77a3dcc44d_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_9758____7db821f995(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        return value_13(value_16)
                    return _Function(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_9758____7db821f995, invoke, clone, state._function_code(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_9758____7db821f995), (state, capture0,))
                value_17 = _roots.keep(value_13(value_12))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_7, value_8, value_9, value_10, value_18)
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
            try:
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_12093____32b39f5355 = False
def fn_chunk_react_mjs_t2p_fn_12093____32b39f5355(state, local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3, local_t2p_l987_128bf4d0e4_4):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12093____32b39f5355"
    global _linked_fn_chunk_react_mjs_t2p_fn_12093____32b39f5355, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_12093____32b39f5355:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_12093____32b39f5355 = True
    with state._heap.frame(state, (local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3, local_t2p_l987_128bf4d0e4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l983_a39571ced0_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("H")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l988_22dce53925_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l988_22dce53925_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l988_22dce53925_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "useCacheRefresh"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l989_7163d6439f_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l989_7163d6439f_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l988_22dce53925_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l989_7163d6439f_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l990_71e5d6f3a1_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l990_71e5d6f3a1_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l988_22dce53925_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l989_7163d6439f_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l991_c63456b38a_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l991_c63456b38a_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_12918____fe5ef57579 = False
def fn_chunk_react_mjs_t2p_fn_12918____fe5ef57579(state, local_t2p_l1115_dbd1b89ee8_0, local_t2p_l1116_2736728410_1, local_t2p_l1117_af23be2dfd_2, local_t2p_l1118_aebb9bd0d5_3, local_t2p_l1119_a7f4635d43_4):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12918____fe5ef57579"
    global _linked_fn_chunk_react_mjs_t2p_fn_12918____fe5ef57579, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_12918____fe5ef57579:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_12918____fe5ef57579 = True
    with state._heap.frame(state, (local_t2p_l1115_dbd1b89ee8_0, local_t2p_l1116_2736728410_1, local_t2p_l1117_af23be2dfd_2, local_t2p_l1118_aebb9bd0d5_3, local_t2p_l1119_a7f4635d43_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1115_dbd1b89ee8_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("H")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1120_c39107b961_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1120_c39107b961_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1120_c39107b961_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "useId"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1121_bb05cbfa67_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1121_bb05cbfa67_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1120_c39107b961_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1121_bb05cbfa67_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1122_b3c1f89f72_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1122_b3c1f89f72_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1122_b3c1f89f72_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1120_c39107b961_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1121_bb05cbfa67_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l1123_ac5b5e871f_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l1123_ac5b5e871f_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_13226____a297bf1217 = False
def fn_chunk_react_mjs_t2p_fn_13226____a297bf1217(state, local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1, local_t2p_l1164_4b9bf41520_2, local_t2p_l1165_8bd52573a1_3, local_t2p_l1166_b1b476dc6f_4, local_t2p_l1167_fd2efa5cf4_5, local_t2p_l1168_3f78e27409_6):
    "Generated function: fn_chunk_react_mjs_t2p_fn_13226____a297bf1217"
    global _linked_fn_chunk_react_mjs_t2p_fn_13226____a297bf1217, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_13226____a297bf1217:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_13226____a297bf1217 = True
    with state._heap.frame(state, (local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1, local_t2p_l1164_4b9bf41520_2, local_t2p_l1165_8bd52573a1_3, local_t2p_l1166_b1b476dc6f_4, local_t2p_l1167_fd2efa5cf4_5, local_t2p_l1168_3f78e27409_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1162_e6a8369cc0_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("H")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1169_09211bbcc4_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1169_09211bbcc4_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1169_09211bbcc4_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "useLayoutEffect"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1170_35fe6f9258_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1170_35fe6f9258_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1169_09211bbcc4_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1170_35fe6f9258_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l1171_ea6239606a_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l1171_ea6239606a_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1169_09211bbcc4_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1170_35fe6f9258_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l1167_fd2efa5cf4_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l1168_3f78e27409_6.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l1172_1d2f792765_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l1172_1d2f792765_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_139____5923d6ab3f = False
def fn_chunk_react_mjs_t2p_call_139____5923d6ab3f(state, local_t2p_l1594_3dcc330c67_0, local_t2p_l1595_1da9b876fe_1, local_t2p_l1596_c4e2ed7e59_2, local_t2p_l1597_81ec187a82_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_139____5923d6ab3f"
    global _linked_fn_chunk_react_mjs_t2p_call_139____5923d6ab3f, unit_c5fed1039dd5, unit_c6ab4ad0ba78
    if not _linked_fn_chunk_react_mjs_t2p_call_139____5923d6ab3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        _linked_fn_chunk_react_mjs_t2p_call_139____5923d6ab3f = True
    with state._heap.frame(state, (local_t2p_l1594_3dcc330c67_0, local_t2p_l1595_1da9b876fe_1, local_t2p_l1596_c4e2ed7e59_2, local_t2p_l1597_81ec187a82_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1597_81ec187a82_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1594_3dcc330c67_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1595_1da9b876fe_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1597_81ec187a82_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_fn_139____80e2483360(state, value_6, value_8, value_10, value_15)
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
