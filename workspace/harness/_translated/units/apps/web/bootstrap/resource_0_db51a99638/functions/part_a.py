# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_resource_0_mjs_t2p_top_1543____a0ad5e0193(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_1543____a0ad5e0193"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6 = False
def fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6, unit_6f581fc356f0, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6 = True
    with state._heap.frame(state, (local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l150_e87f8ce08f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l150_e87f8ce08f_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("factory_1127")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l151_9fc4f6207a_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l151_9fc4f6207a_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "create"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l152_3241db987f_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l151_9fc4f6207a_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l152_3241db987f_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l153_32630c5be0_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l153_32630c5be0_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l153_32630c5be0_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l151_9fc4f6207a_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l152_3241db987f_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l150_e87f8ce08f_3.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("options_1112")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_35], 1))
                            local_t2p_l154_d6377fcd0c_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l154_d6377fcd0c_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l150_e87f8ce08f_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l147_f90dc91665_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l148_6d4368a803_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l149_a3697c3e83_2.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                def value_53(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture2.get()
                        value_59 = _Cell(value_58)
                        return value_53(value_55, value_57, value_59)
                    return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17), (state, capture0, capture1, capture2,))
                value_60 = _roots.keep(value_53(value_48, value_50, value_52))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_61)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd = False
def fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd(state, local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd, unit_2a4ff9200202, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd = True
    with state._heap.frame(state, (local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l180_1b5db7117d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l180_1b5db7117d_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l177_6943ff4e80_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l178_3fae759af4_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l179_3f91bb9e57_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture1.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture2.get()
                                value_24 = _Cell(value_23)
                                return value_18(value_20, value_22, value_24)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186), (state, capture0, capture1, capture2,))
                        value_25 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l180_1b5db7117d_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l177_6943ff4e80_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l178_3fae759af4_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l179_3f91bb9e57_2.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        def value_36(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_a75de213592d.fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_37 = capture0.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture1.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture2.get()
                                value_42 = _Cell(value_41)
                                return value_36(value_38, value_40, value_42)
                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa), (state, capture0, capture1, capture2,))
                        value_43 = _roots.keep(value_36(value_31, value_33, value_35))
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_44)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e = False
def fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e(state, local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e, unit_4c2ce7d21b60, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e = True
    with state._heap.frame(state, (local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l470_0dc2b312c2_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("createOptions_5504")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("signal")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l471_c83676c4ec_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l471_c83676c4ec_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l471_c83676c4ec_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "throwIfAborted"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l472_0e053d156a_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l472_0e053d156a_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l471_c83676c4ec_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l472_0e053d156a_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l473_c953517ffb_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l473_c953517ffb_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l473_c953517ffb_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l471_c83676c4ec_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l472_0e053d156a_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l474_1c07885d0b_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l474_1c07885d0b_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l470_0dc2b312c2_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l467_77efe3b9a4_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l468_2160f67ed6_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l469_aa49a37ac2_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_5497_5571_5614__c2f221806d(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        return value_47(value_49, value_51, value_53)
                    return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_5497_5571_5614__c2f221806d, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_5497_5571_5614__c2f221806d), (state, capture0, capture1, capture2,))
                value_54 = _roots.keep(value_47(value_42, value_44, value_46))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23 = False
def fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23(state, local_t2p_l483_22f2ebc3d5_0, local_t2p_l484_6f79ce13b2_1, local_t2p_l485_5c45851d91_2, local_t2p_l486_cac44bebe9_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23, unit_0f7ae018257e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23 = True
    with state._heap.frame(state, (local_t2p_l483_22f2ebc3d5_0, local_t2p_l484_6f79ce13b2_1, local_t2p_l485_5c45851d91_2, local_t2p_l486_cac44bebe9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l486_cac44bebe9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("frame_5523")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l486_cac44bebe9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l483_22f2ebc3d5_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l484_6f79ce13b2_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l485_5c45851d91_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4 = False
def fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4(state, local_t2p_l653_07b27e793e_0, local_t2p_l654_678a640f03_1, local_t2p_l655_353af15445_2, local_t2p_l656_cd98ff9fb5_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4, unit_3d0c4d3b503e, unit_891d62c5f64a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4 = True
    with state._heap.frame(state, (local_t2p_l653_07b27e793e_0, local_t2p_l654_678a640f03_1, local_t2p_l655_353af15445_2, local_t2p_l656_cd98ff9fb5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l656_cd98ff9fb5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l656_cd98ff9fb5_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l653_07b27e793e_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l654_678a640f03_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l655_353af15445_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture1.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture2.get()
                                value_24 = _Cell(value_23)
                                return value_18(value_20, value_22, value_24)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb), (state, capture0, capture1, capture2,))
                        value_25 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l656_cd98ff9fb5_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l653_07b27e793e_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l654_678a640f03_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l655_353af15445_2.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        def value_36(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_37 = capture0.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture1.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture2.get()
                                value_42 = _Cell(value_41)
                                return value_36(value_38, value_40, value_42)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0), (state, capture0, capture1, capture2,))
                        value_43 = _roots.keep(value_36(value_31, value_33, value_35))
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_44)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5 = False
def fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5(state, local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5, unit_6f581fc356f0, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5 = True
    with state._heap.frame(state, (local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l677_94601467aa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:2496:2502:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l677_94601467aa_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l674_d1ce2788bf_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l675_4094721b58_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l676_0cbaeab165_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_20(value_22, value_24, value_26)
                    return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4), (state, capture0, capture1, capture2,))
                value_27 = _roots.keep(value_20(value_15, value_17, value_19))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_13, value_28, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329 = False
def fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329(state, local_t2p_l742_10aee942ea_0, local_t2p_l743_aba8945b7f_1, local_t2p_l744_2ee26dfba0_2, local_t2p_l745_f8b0d923a9_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329, unit_a28d0c353178, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329 = True
    with state._heap.frame(state, (local_t2p_l742_10aee942ea_0, local_t2p_l743_aba8945b7f_1, local_t2p_l744_2ee26dfba0_2, local_t2p_l745_f8b0d923a9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l745_f8b0d923a9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l745_f8b0d923a9_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:2408:2416:parameterInput")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l745_f8b0d923a9_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l742_10aee942ea_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l743_aba8945b7f_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l744_2ee26dfba0_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2408_2416__5628c067b5(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2408_2416__5628c067b5, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2408_2416__5628c067b5), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1 = False
def fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1(state, local_t2p_l978_83591d0c96_0, local_t2p_l979_34bd622c05_1, local_t2p_l980_a8ab78fe8b_2, local_t2p_l981_fdcc19d9fb_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1, unit_2a4ff9200202, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1 = True
    with state._heap.frame(state, (local_t2p_l978_83591d0c96_0, local_t2p_l979_34bd622c05_1, local_t2p_l980_a8ab78fe8b_2, local_t2p_l981_fdcc19d9fb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l981_fdcc19d9fb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_3261")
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
                value_11 = local_t2p_l981_fdcc19d9fb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l978_83591d0c96_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l979_34bd622c05_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l980_a8ab78fe8b_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_method_4346____398ba53a0f = False
def fn_resource_0_mjs_t2p_method_4346____398ba53a0f(state, local_t2p_l1027_13f322c0dc_0, local_t2p_l1028_479a90378c_1, local_t2p_l1029_2426763fb3_2, local_t2p_l1030_27ce635381_3):
    "Generated function: fn_resource_0_mjs_t2p_method_4346____398ba53a0f"
    global _linked_fn_resource_0_mjs_t2p_method_4346____398ba53a0f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_4346____398ba53a0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_4346____398ba53a0f = True
    with state._heap.frame(state, (local_t2p_l1027_13f322c0dc_0, local_t2p_l1028_479a90378c_1, local_t2p_l1029_2426763fb3_2, local_t2p_l1030_27ce635381_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1030_27ce635381_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("disposal")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = 0.0
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_10,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_9, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1030_27ce635381_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("disposal")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        raise _Return(value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = local_t2p_l1030_27ce635381_3.get()
                                    local_t2p_l1031_6529ea265b_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_27)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1031_6529ea265b_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = "close"
                                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_31,))
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_30, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    local_t2p_l1032_ef2c76b35d_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l1032_ef2c76b35d_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l1031_6529ea265b_27
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = local_t2p_l1032_ef2c76b35d_34
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_37, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    local_t2p_l1033_2226c52d3e_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l1033_2226c52d3e_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_42 = local_t2p_l1033_2226c52d3e_40
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l1031_6529ea265b_27
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l1032_ef2c76b35d_34
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                with _roots.heap.scope_context:
                                    try:
                                        value_48 = _Vector([], 0)
                                        local_t2p_l1034_89709077ed_48 = _roots.bind(_Cell(value_48))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_50 = _roots.keep(local_t2p_l1034_89709077ed_48)
                                    value_51 = value_50
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_43, value_45, value_47, value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = value_53
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_55 = local_t2p_l1030_27ce635381_3.get()
                                    local_t2p_l1035_96afe2a29e_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l1035_96afe2a29e_55)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_57 = "disposal"
                                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_57,))
                                    local_t2p_l1036_fc230e2556_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l1036_fc230e2556_58)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_60():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_61 = _Cell("Promise")
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _Cell(True)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_61, value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    local_t2p_l1037_810c09e7d3_63 = value_63
                                                    _roots.scopes[-1].append(local_t2p_l1037_810c09e7d3_63)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_65 = local_t2p_l1037_810c09e7d3_63
                                                    value_66 = _Cell(value_65)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = "resolve"
                                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_67,))
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_66, value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    local_t2p_l1038_e517f62b16_70 = value_70
                                                    _roots.scopes[-1].append(local_t2p_l1038_e517f62b16_70)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_72 = local_t2p_l1037_810c09e7d3_63
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = local_t2p_l1038_e517f62b16_70
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_73, value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    local_t2p_l1039_1785849b0e_76 = value_76
                                                    _roots.scopes[-1].append(local_t2p_l1039_1785849b0e_76)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_78 = local_t2p_l1039_1785849b0e_76
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = local_t2p_l1037_810c09e7d3_63
                                                value_81 = _Cell(value_80)
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = local_t2p_l1038_e517f62b16_70
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_84 = _Vector([], 0)
                                                        local_t2p_l1040_4a3a623d6b_84 = _roots.bind(_Cell(value_84))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_86 = _roots.keep(local_t2p_l1040_4a3a623d6b_84)
                                                    value_87 = value_86
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_79, value_81, value_83, value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = value_89
                                            return value_90
                                        value_91 = _roots.keep(value_60())
                                        local_t2p_l1041_ac7d1b4b58_91 = value_91
                                        _roots.scopes[-1].append(local_t2p_l1041_ac7d1b4b58_91)
                                    _stmt_stack.append([])
                                    try:
                                        value_93 = local_t2p_l1035_96afe2a29e_55
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l1036_fc230e2556_58
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l1041_ac7d1b4b58_91
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(True)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_94, value_96, value_98, value_99)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_101 = local_t2p_l1041_ac7d1b4b58_91
                                    value_102 = value_101
                                value_103 = _roots.keep(value_102)
                    except _Thrown as value_26:
                        if value_26.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l1042_a61ab5391d_103 = _roots.bind(_Cell(value_26.value))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_105 = local_t2p_l1030_27ce635381_3.get()
                                            local_t2p_l1043_5ebca06a31_105 = _roots.bind(_Cell(value_105))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_107 = "disposal"
                                            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_107,))
                                            local_t2p_l1044_8a09be45bd_108 = _roots.bind(_Cell(value_108))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_110():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_111 = _Cell("Promise")
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = _Cell(True)
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_111, value_112)
                                                            _stmt_stack[-1].append(value_113)
                                                            local_t2p_l1045_ab2d5a769b_113 = value_113
                                                            _roots.scopes[-1].append(local_t2p_l1045_ab2d5a769b_113)
                                                        with _roots.heap.statement_context:
                                                            value_115 = local_t2p_l1045_ab2d5a769b_113
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = "reject"
                                                            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_117,))
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_116, value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            local_t2p_l1046_8a5979f102_120 = value_120
                                                            _roots.scopes[-1].append(local_t2p_l1046_8a5979f102_120)
                                                        with _roots.heap.statement_context:
                                                            value_122 = local_t2p_l1045_ab2d5a769b_113
                                                            value_123 = _Cell(value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = local_t2p_l1046_8a5979f102_120
                                                            value_125 = _Cell(value_124)
                                                            _stmt_stack[-1].append(value_125)
                                                            value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_123, value_125)
                                                            _stmt_stack[-1].append(value_126)
                                                            local_t2p_l1047_ebda1aa032_126 = value_126
                                                            _roots.scopes[-1].append(local_t2p_l1047_ebda1aa032_126)
                                                        value_128 = local_t2p_l1047_ebda1aa032_126
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = local_t2p_l1045_ab2d5a769b_113
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = local_t2p_l1046_8a5979f102_120
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_134 = local_t2p_l1028_479a90378c_1.get()
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = _Cell(value_134)
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell(value_136)
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = _Cell("ScriptRealmError")
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_137, value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = _Cell(value_139)
                                                                _stmt_stack[-1].append(value_140)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                                _stmt_stack[-1].append(value_141)
                                                                                local_t2p_l1048_766e164b27_141 = value_141
                                                                                _roots.scopes[-1].append(local_t2p_l1048_766e164b27_141)
                                                                            with _roots.heap.statement_context:
                                                                                value_143 = local_t2p_l1048_766e164b27_141
                                                                                value_144 = _Cell(value_143)
                                                                                _stmt_stack[-1].append(value_144)
                                                                                value_145 = _Cell("stage")
                                                                                _stmt_stack[-1].append(value_145)
                                                                                value_146 = "dispose"
                                                                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_146,))
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = _Cell(value_147)
                                                                                _stmt_stack[-1].append(value_148)
                                                                                value_149 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_144, value_145, value_148)
                                                                            with _roots.heap.statement_context:
                                                                                value_150 = local_t2p_l1048_766e164b27_141
                                                                                value_151 = _Cell(value_150)
                                                                                _stmt_stack[-1].append(value_151)
                                                                                value_152 = _Cell("realmId")
                                                                                _stmt_stack[-1].append(value_152)
                                                                                value_153 = local_t2p_l1030_27ce635381_3.get()
                                                                                _stmt_stack[-1].append(value_153)
                                                                                value_154 = _Cell(value_153)
                                                                                _stmt_stack[-1].append(value_154)
                                                                                value_155 = _Cell("id")
                                                                                _stmt_stack[-1].append(value_155)
                                                                                value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_154, value_155)
                                                                                _stmt_stack[-1].append(value_156)
                                                                                value_157 = _Cell(value_156)
                                                                                _stmt_stack[-1].append(value_157)
                                                                                value_158 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_151, value_152, value_157)
                                                                            with _roots.heap.statement_context:
                                                                                value_159 = local_t2p_l1048_766e164b27_141
                                                                                value_160 = _Cell(value_159)
                                                                                _stmt_stack[-1].append(value_160)
                                                                                value_161 = _Cell("message")
                                                                                _stmt_stack[-1].append(value_161)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_162 = _Cell("JSON")
                                                                                        _stmt_stack[-1].append(value_162)
                                                                                        value_163 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_163)
                                                                                        value_164 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_162, value_163)
                                                                                        _stmt_stack[-1].append(value_164)
                                                                                        local_t2p_l1049_1a0bc7ea77_164 = value_164
                                                                                        _roots.scopes[-1].append(local_t2p_l1049_1a0bc7ea77_164)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_166 = local_t2p_l1049_1a0bc7ea77_164
                                                                                        value_167 = _Cell(value_166)
                                                                                        _stmt_stack[-1].append(value_167)
                                                                                        value_168 = "stringify"
                                                                                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_168,))
                                                                                        _stmt_stack[-1].append(value_169)
                                                                                        value_170 = _Cell(value_169)
                                                                                        _stmt_stack[-1].append(value_170)
                                                                                        value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_167, value_170)
                                                                                        _stmt_stack[-1].append(value_171)
                                                                                        local_t2p_l1050_c6e972a369_171 = value_171
                                                                                        _roots.scopes[-1].append(local_t2p_l1050_c6e972a369_171)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_173 = local_t2p_l1049_1a0bc7ea77_164
                                                                                        value_174 = _Cell(value_173)
                                                                                        _stmt_stack[-1].append(value_174)
                                                                                        value_175 = local_t2p_l1050_c6e972a369_171
                                                                                        value_176 = _Cell(value_175)
                                                                                        _stmt_stack[-1].append(value_176)
                                                                                        value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_174, value_176)
                                                                                        _stmt_stack[-1].append(value_177)
                                                                                        local_t2p_l1051_c275c7fbfe_177 = value_177
                                                                                        _roots.scopes[-1].append(local_t2p_l1051_c275c7fbfe_177)
                                                                                    value_179 = local_t2p_l1051_c275c7fbfe_177
                                                                                    value_180 = _Cell(value_179)
                                                                                    _stmt_stack[-1].append(value_180)
                                                                                    value_181 = local_t2p_l1049_1a0bc7ea77_164
                                                                                    value_182 = _Cell(value_181)
                                                                                    _stmt_stack[-1].append(value_182)
                                                                                    value_183 = local_t2p_l1050_c6e972a369_171
                                                                                    value_184 = _Cell(value_183)
                                                                                    _stmt_stack[-1].append(value_184)
                                                                                    def value_185():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_186 = local_t2p_l1030_27ce635381_3.get()
                                                                                                _stmt_stack[-1].append(value_186)
                                                                                                value_187 = _Cell(value_186)
                                                                                                _stmt_stack[-1].append(value_187)
                                                                                                value_188 = _Cell("id")
                                                                                                _stmt_stack[-1].append(value_188)
                                                                                                value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_187, value_188)
                                                                                                _stmt_stack[-1].append(value_189)
                                                                                                value_190 = _Cell(value_189)
                                                                                                _stmt_stack[-1].append(value_190)
                                                                                                value_191 = _roots.keep(_Vector([value_190], 1))
                                                                                                local_t2p_l1052_78b45c0cec_191 = _roots.bind(_Cell(value_191))
                                                                                            value_193 = _roots.keep(local_t2p_l1052_78b45c0cec_191)
                                                                                            value_194 = value_193
                                                                                        return value_194
                                                                                    value_195 = _roots.keep(value_185())
                                                                                    value_196 = _Cell(value_195)
                                                                                    _stmt_stack[-1].append(value_196)
                                                                                    value_197 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_180, value_182, value_184, value_196)
                                                                                    _stmt_stack[-1].append(value_197)
                                                                                    value_198 = value_197
                                                                                value_199 = _Cell(value_198)
                                                                                _stmt_stack[-1].append(value_199)
                                                                                value_200 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_199)
                                                                                value_201 = value_200 + ""
                                                                                value_202 = "script-realms: could not dispose " + value_201
                                                                                value_203 = value_202
                                                                                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_203,))
                                                                                _stmt_stack[-1].append(value_204)
                                                                                value_205 = _Cell(value_204)
                                                                                _stmt_stack[-1].append(value_205)
                                                                                value_206 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_160, value_161, value_205)
                                                                            with _roots.heap.statement_context:
                                                                                value_207 = local_t2p_l1048_766e164b27_141
                                                                                value_208 = _Cell(value_207)
                                                                                _stmt_stack[-1].append(value_208)
                                                                                value_209 = _Cell("cause")
                                                                                _stmt_stack[-1].append(value_209)
                                                                                value_210 = local_t2p_l1042_a61ab5391d_103.get()
                                                                                _stmt_stack[-1].append(value_210)
                                                                                value_211 = _Cell(value_210)
                                                                                _stmt_stack[-1].append(value_211)
                                                                                value_212 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_208, value_209, value_211)
                                                                            value_213 = local_t2p_l1048_766e164b27_141
                                                                            value_214 = value_213
                                                                        value_215 = _Cell(value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = _roots.keep(_Vector([value_215], 1))
                                                                        local_t2p_l1053_2918442e62_216 = _roots.bind(_Cell(value_216))
                                                                    value_218 = _roots.keep(local_t2p_l1053_2918442e62_216)
                                                                    value_219 = value_218
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_140, value_220)
                                                                _stmt_stack[-1].append(value_221)
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = _roots.keep(_Vector([value_222], 1))
                                                                local_t2p_l1054_6d22659b4b_223 = _roots.bind(_Cell(value_223))
                                                            value_225 = _roots.keep(local_t2p_l1054_6d22659b4b_223)
                                                            value_226 = value_225
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_129, value_131, value_133, value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = value_228
                                                    local_t2p_l1055_c754651b30_229 = value_229
                                                    _roots.scopes[-1].append(local_t2p_l1055_c754651b30_229)
                                                _stmt_stack.append([])
                                                try:
                                                    value_231 = local_t2p_l1043_5ebca06a31_105.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = local_t2p_l1044_8a09be45bd_108.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell(value_233)
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = local_t2p_l1055_c754651b30_229
                                                    value_236 = _Cell(value_235)
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = _Cell(True)
                                                    _stmt_stack[-1].append(value_237)
                                                    value_238 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_232, value_234, value_236, value_237)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_239 = local_t2p_l1055_c754651b30_229
                                                value_240 = value_239
                                            return value_240
                                        value_241 = _roots.keep(value_110())
                                        value_242 = value_241
                        else:
                            raise
                except BaseException as value_26:
                    value_25 = value_26
                if not isinstance(value_25, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_25):
                            pass
                    except BaseException as value_26:
                        value_25 = value_26
                if value_25 is not None:
                    raise value_25
            _stmt_stack.append([])
            try:
                value_243 = local_t2p_l1030_27ce635381_3.get()
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell("disposal")
                _stmt_stack[-1].append(value_245)
                value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_244, value_245)
                _stmt_stack[-1].append(value_246)
                raise _Return(value_246)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_247)
                raise _Return(value_247)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_construct_1987____92739d7177 = False
def fn_resource_0_mjs_t2p_construct_1987____92739d7177(state, local_t2p_l1185_7b73861719_0, local_t2p_l1186_950a6d2e5f_1, local_t2p_l1187_2a81d63ded_2, local_t2p_l1188_6e0034f751_3, local_t2p_l1189_3bb59b895a_4, local_t2p_l1190_7168b3a1f4_5):
    "Generated function: fn_resource_0_mjs_t2p_construct_1987____92739d7177"
    global _linked_fn_resource_0_mjs_t2p_construct_1987____92739d7177, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_construct_1987____92739d7177:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_construct_1987____92739d7177 = True
    with state._heap.frame(state, (local_t2p_l1185_7b73861719_0, local_t2p_l1186_950a6d2e5f_1, local_t2p_l1187_2a81d63ded_2, local_t2p_l1188_6e0034f751_3, local_t2p_l1189_3bb59b895a_4, local_t2p_l1190_7168b3a1f4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1185_7b73861719_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1186_950a6d2e5f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1187_2a81d63ded_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1188_6e0034f751_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1189_3bb59b895a_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1189_3bb59b895a_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1189_3bb59b895a_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(2.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1189_3bb59b895a_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(3.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1189_3bb59b895a_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(4.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1190_7168b3a1f4_5.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_ctor_1987____55c0a0cebb(state, value_8, value_10, value_12, value_14, value_19, value_24, value_29, value_34, value_39, value_41)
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

_linked_fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06 = False
def fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06(state, local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06"
    global _linked_fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06, unit_0f7ae018257e, unit_232313f05355, unit_2d3b924127bd, unit_3d0c4d3b503e, unit_48257737a064, unit_6f581fc356f0, unit_891d62c5f64a, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06 = True
    with state._heap.frame(state, (local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("IFrameScriptRealm")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1193_dbd913d0dd_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1193_dbd913d0dd_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l1194_eb8a6869ea_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1194_eb8a6869ea_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("IFrameScriptRealm")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1193_dbd913d0dd_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1191_f17017950f_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5):
                                return fn_resource_0_mjs_t2p_construct_1987____92739d7177(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture2.get()
                                value_22 = _Cell(value_21)
                                return value_16(value_18, value_20, value_22)
                            return _Function(fn_resource_0_mjs_t2p_construct_1987____92739d7177, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_construct_1987____92739d7177), (state, capture0, capture1, capture2,))
                        value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1194_eb8a6869ea_7
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_9, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1195_3eea0226e0_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1195_3eea0226e0_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1195_3eea0226e0_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("prototype")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l1196_a0afc2fcaa_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l1196_a0afc2fcaa_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1196_a0afc2fcaa_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("expose")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("expose")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(1.0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l1193_dbd913d0dd_5
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1191_f17017950f_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                return value_45(value_47, value_49, value_51)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91), (state, capture0, capture1, capture2,))
                        value_52 = _roots.keep(value_45(value_40, value_42, value_44))
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_37, value_38, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_35, value_36, value_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l1196_a0afc2fcaa_32
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("execute")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("execute")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(1.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l1193_dbd913d0dd_5
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l1191_f17017950f_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        def value_68(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_a75de213592d.fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_69 = capture0.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                return value_68(value_70, value_72, value_74)
                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4), (state, capture0, capture1, capture2,))
                        value_75 = _roots.keep(value_68(value_63, value_65, value_67))
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_60, value_61, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_58, value_59, value_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l1196_a0afc2fcaa_32
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("dispose")
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("dispose")
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(0.0)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l1193_dbd913d0dd_5
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l1191_f17017950f_0.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        def value_91(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_4346____5577fb5796(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_92 = capture0.get()
                                value_93 = _Cell(value_92)
                                value_94 = capture1.get()
                                value_95 = _Cell(value_94)
                                value_96 = capture2.get()
                                value_97 = _Cell(value_96)
                                return value_91(value_93, value_95, value_97)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_4346____5577fb5796, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_4346____5577fb5796), (state, capture0, capture1, capture2,))
                        value_98 = _roots.keep(value_91(value_86, value_88, value_90))
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_83, value_84, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_81, value_82, value_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l1196_a0afc2fcaa_32
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("close")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("close")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(0.0)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l1193_dbd913d0dd_5
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l1191_f17017950f_0.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        def value_114(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_4692____9330498e95(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_115 = capture0.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture1.get()
                                value_118 = _Cell(value_117)
                                value_119 = capture2.get()
                                value_120 = _Cell(value_119)
                                return value_114(value_116, value_118, value_120)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_4692____9330498e95, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_4692____9330498e95), (state, capture0, capture1, capture2,))
                        value_121 = _roots.keep(value_114(value_109, value_111, value_113))
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_106, value_107, value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_104, value_105, value_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_126 = local_t2p_l1196_a0afc2fcaa_32
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("assertLive")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("assertLive")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(2.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l1193_dbd913d0dd_5
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l1191_f17017950f_0.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        def value_137(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_4865____be89ce8fef(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_138 = capture0.get()
                                value_139 = _Cell(value_138)
                                value_140 = capture1.get()
                                value_141 = _Cell(value_140)
                                value_142 = capture2.get()
                                value_143 = _Cell(value_142)
                                return value_137(value_139, value_141, value_143)
                            return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_4865____be89ce8fef, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_4865____be89ce8fef), (state, capture0, capture1, capture2,))
                        value_144 = _roots.keep(value_137(value_132, value_134, value_136))
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_129, value_130, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_127, value_128, value_147)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l1196_a0afc2fcaa_32
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("executionError")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("executionError")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(2.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l1193_dbd913d0dd_5
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l1191_f17017950f_0.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        def value_160(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_5158____70ee650abc(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_161 = capture0.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture1.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture2.get()
                                value_166 = _Cell(value_165)
                                return value_160(value_162, value_164, value_166)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_5158____70ee650abc, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_5158____70ee650abc), (state, capture0, capture1, capture2,))
                        value_167 = _roots.keep(value_160(value_155, value_157, value_159))
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_152, value_153, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_150, value_151, value_170)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l1193_dbd913d0dd_5
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l1195_3eea0226e0_27
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_173, value_175)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_177 = local_t2p_l1195_3eea0226e0_27
                    value_178 = value_177
                _roots.operands[0].append(value_178)
                return value_178
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_14315____f78da085fa = False
def fn_resource_0_mjs_t2p_fn_14315____f78da085fa(state, local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1, local_t2p_l1746_0f8e5d6a4a_2, local_t2p_l1747_13cc937230_3, local_t2p_l1748_bf64237973_4, local_t2p_l1749_56fde570e9_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_14315____f78da085fa"
    global _linked_fn_resource_0_mjs_t2p_fn_14315____f78da085fa, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_14315____f78da085fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_14315____f78da085fa = True
    with state._heap.frame(state, (local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1, local_t2p_l1746_0f8e5d6a4a_2, local_t2p_l1747_13cc937230_3, local_t2p_l1748_bf64237973_4, local_t2p_l1749_56fde570e9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l1748_bf64237973_4.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell("options")
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("priority")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l1750_e488db930d_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l1750_e488db930d_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l1750_e488db930d_13
                            value_16 = value_15.tag
                            value_17 = value_16 == 0
                            value_18 = value_17
                            if not value_17:
                                value_19 = local_t2p_l1750_e488db930d_13
                                value_20 = value_19.tag
                                value_21 = value_20 == 1
                                value_18 = value_21
                            if value_18:
                                value_23 = 0.0
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_22 = value_24
                            else:
                                value_25 = local_t2p_l1750_e488db930d_13
                                value_22 = value_25
                            value_26 = _roots.keep(value_22)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l1749_56fde570e9_5.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("options")
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_29, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("priority")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l1751_5e65aafe8c_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l1751_5e65aafe8c_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l1751_5e65aafe8c_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 0
                            value_39 = value_38
                            if not value_38:
                                value_40 = local_t2p_l1751_5e65aafe8c_34
                                value_41 = value_40.tag
                                value_42 = value_41 == 1
                                value_39 = value_42
                            if value_39:
                                value_44 = 0.0
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_43 = value_45
                            else:
                                value_46 = local_t2p_l1751_5e65aafe8c_34
                                value_43 = value_46
                            value_47 = _roots.keep(value_43)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_27, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l1752_a379a55461_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l1752_a379a55461_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l1752_a379a55461_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_52)
                    if value_53:
                        value_55 = local_t2p_l1752_a379a55461_49
                        value_54 = value_55
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l1748_bf64237973_4.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("options")
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell("order")
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_60, value_61)
                                _stmt_stack[-1].append(value_62)
                                local_t2p_l1753_86c471d44f_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l1753_86c471d44f_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = local_t2p_l1753_86c471d44f_62
                            value_65 = value_64.tag
                            value_66 = value_65 == 0
                            value_67 = value_66
                            if not value_66:
                                value_68 = local_t2p_l1753_86c471d44f_62
                                value_69 = value_68.tag
                                value_70 = value_69 == 1
                                value_67 = value_70
                            if value_67:
                                value_72 = 0.0
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_71 = value_73
                            else:
                                value_74 = local_t2p_l1753_86c471d44f_62
                                value_71 = value_74
                            value_75 = _roots.keep(value_71)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l1749_56fde570e9_5.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("options")
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell("order")
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l1754_c6fa8987d4_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l1754_c6fa8987d4_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_85 = local_t2p_l1754_c6fa8987d4_83
                            value_86 = value_85.tag
                            value_87 = value_86 == 0
                            value_88 = value_87
                            if not value_87:
                                value_89 = local_t2p_l1754_c6fa8987d4_83
                                value_90 = value_89.tag
                                value_91 = value_90 == 1
                                value_88 = value_91
                            if value_88:
                                value_93 = 0.0
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_93,))
                                _stmt_stack[-1].append(value_94)
                                value_92 = value_94
                            else:
                                value_95 = local_t2p_l1754_c6fa8987d4_83
                                value_92 = value_95
                            value_96 = _roots.keep(value_92)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_76, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_54 = value_98
                    value_99 = _roots.keep(value_54)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_15117____c3477b6c2b = False
def fn_resource_0_mjs_t2p_call_15117____c3477b6c2b(state, local_t2p_l1779_f7c40e9cf6_0, local_t2p_l1780_ea4bdc3f08_1, local_t2p_l1781_1b4cc8ff69_2, local_t2p_l1782_c3dc9bbc4e_3, local_t2p_l1783_c846255eaf_4, local_t2p_l1784_efa9f9f464_5):
    "Generated function: fn_resource_0_mjs_t2p_call_15117____c3477b6c2b"
    global _linked_fn_resource_0_mjs_t2p_call_15117____c3477b6c2b, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_15117____c3477b6c2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_15117____c3477b6c2b = True
    with state._heap.frame(state, (local_t2p_l1779_f7c40e9cf6_0, local_t2p_l1780_ea4bdc3f08_1, local_t2p_l1781_1b4cc8ff69_2, local_t2p_l1782_c3dc9bbc4e_3, local_t2p_l1783_c846255eaf_4, local_t2p_l1784_efa9f9f464_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1779_f7c40e9cf6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1780_ea4bdc3f08_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1784_efa9f9f464_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1781_1b4cc8ff69_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1782_c3dc9bbc4e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1784_efa9f9f464_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_15117____909fa5fe31(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_fn_16500____eca18ee6dc = False
def fn_resource_0_mjs_t2p_fn_16500____eca18ee6dc(state, local_t2p_l2187_98a3ab2c70_0, local_t2p_l2188_503b36c4b5_1, local_t2p_l2189_c95ce782d4_2, local_t2p_l2190_68946f6079_3, local_t2p_l2191_fdd3f9dae6_4, local_t2p_l2192_5d1ef80db9_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_16500____eca18ee6dc"
    global _linked_fn_resource_0_mjs_t2p_fn_16500____eca18ee6dc, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_16500____eca18ee6dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_16500____eca18ee6dc = True
    with state._heap.frame(state, (local_t2p_l2187_98a3ab2c70_0, local_t2p_l2188_503b36c4b5_1, local_t2p_l2189_c95ce782d4_2, local_t2p_l2190_68946f6079_3, local_t2p_l2191_fdd3f9dae6_4, local_t2p_l2192_5d1ef80db9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l2193_ac1846a32d_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2193_ac1846a32d_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l2193_ac1846a32d_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l2192_5d1ef80db9_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("registrant")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = 0.0
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_16,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_15, value_20)
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_24)
                        if value_25:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l2194_af407fae4f_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l2194_af407fae4f_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = local_t2p_l2194_af407fae4f_27
                                value_30 = value_29
                            value_26 = value_30
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l2195_c3c4fc91dd_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l2195_c3c4fc91dd_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l2195_c3c4fc91dd_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l2192_5d1ef80db9_5.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_34, value_35, value_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_42 = local_t2p_l2195_c3c4fc91dd_31
                                value_43 = value_42
                            value_26 = value_43
                        value_44 = _Cell(value_26)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_10, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l2193_ac1846a32d_7
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l2192_5d1ef80db9_5.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("options")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("key")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = 0.0
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_56,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_58)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_55, value_60)
                        value_62 = value_61
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_64)
                        if value_65:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l2196_3c6419624f_67 = value_67
                                    _roots.scopes[-1].append(local_t2p_l2196_3c6419624f_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_69 = local_t2p_l2196_3c6419624f_67
                                value_70 = value_69
                            value_66 = value_70
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l2197_874d0bf6f4_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l2197_874d0bf6f4_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l2197_874d0bf6f4_71
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("key")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l2192_5d1ef80db9_5.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("options")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("key")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_74, value_75, value_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_85 = local_t2p_l2197_874d0bf6f4_71
                                value_86 = value_85
                            value_66 = value_86
                        value_87 = _Cell(value_66)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_47, value_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l2193_ac1846a32d_7
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l2192_5d1ef80db9_5.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("options")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("id")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_95, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        with _roots.heap.scope_context:
                            try:
                                value_99 = 0.0
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_99,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_101)
                            value_102 = value_101
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_98, value_103)
                        value_105 = value_104
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_105,))
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_107)
                        if value_108:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_110)
                                    local_t2p_l2198_0cc618c779_110 = value_110
                                    _roots.scopes[-1].append(local_t2p_l2198_0cc618c779_110)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_112 = local_t2p_l2198_0cc618c779_110
                                value_113 = value_112
                            value_109 = value_113
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_114)
                                    local_t2p_l2199_cf8cf7ed6a_114 = value_114
                                    _roots.scopes[-1].append(local_t2p_l2199_cf8cf7ed6a_114)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l2199_cf8cf7ed6a_114
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("id")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l2192_5d1ef80db9_5.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("options")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_120, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("id")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_123, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_117, value_118, value_126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_128 = local_t2p_l2199_cf8cf7ed6a_114
                                value_129 = value_128
                            value_109 = value_129
                        value_130 = _Cell(value_109)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_90, value_130)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l2193_ac1846a32d_7
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l2192_5d1ef80db9_5.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("options")
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_135, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("order")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        with _roots.heap.scope_context:
                            try:
                                value_142 = 0.0
                                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_142,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_144)
                            value_145 = value_144
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_141, value_146)
                        value_148 = value_147
                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_148,))
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_150)
                        if value_151:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_153)
                                    local_t2p_l2200_6ccf5f0f22_153 = value_153
                                    _roots.scopes[-1].append(local_t2p_l2200_6ccf5f0f22_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_155 = local_t2p_l2200_6ccf5f0f22_153
                                value_156 = value_155
                            value_152 = value_156
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_157)
                                    local_t2p_l2201_f1a41e2beb_157 = value_157
                                    _roots.scopes[-1].append(local_t2p_l2201_f1a41e2beb_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l2201_f1a41e2beb_157
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell("order")
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = local_t2p_l2192_5d1ef80db9_5.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell("options")
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_163, value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("order")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_166, value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_160, value_161, value_169)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_171 = local_t2p_l2201_f1a41e2beb_157
                                value_172 = value_171
                            value_152 = value_172
                        value_173 = _Cell(value_152)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_133, value_173)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l2193_ac1846a32d_7
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("priority")
                        _stmt_stack[-1].append(value_177)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_178 = local_t2p_l2192_5d1ef80db9_5.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell("options")
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_179, value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell("priority")
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_182, value_183)
                                _stmt_stack[-1].append(value_184)
                                local_t2p_l2202_b1dbdc3107_184 = value_184
                                _roots.scopes[-1].append(local_t2p_l2202_b1dbdc3107_184)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_186 = local_t2p_l2202_b1dbdc3107_184
                            value_187 = value_186.tag
                            value_188 = value_187 == 0
                            value_189 = value_188
                            if not value_188:
                                value_190 = local_t2p_l2202_b1dbdc3107_184
                                value_191 = value_190.tag
                                value_192 = value_191 == 1
                                value_189 = value_192
                            if value_189:
                                value_194 = 0.0
                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_194,))
                                _stmt_stack[-1].append(value_195)
                                value_193 = value_195
                            else:
                                value_196 = local_t2p_l2202_b1dbdc3107_184
                                value_193 = value_196
                            value_197 = _roots.keep(value_193)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_176, value_177, value_198)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_200 = local_t2p_l2193_ac1846a32d_7
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell("active")
                        _stmt_stack[-1].append(value_202)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_203 = local_t2p_l2188_503b36c4b5_1.get()
                                _stmt_stack[-1].append(value_203)
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204)
                                _stmt_stack[-1].append(value_205)
                                local_t2p_l2203_03124d8564_205 = value_205
                                _roots.scopes[-1].append(local_t2p_l2203_03124d8564_205)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_207 = local_t2p_l2203_03124d8564_205
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = "has"
                                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_209,))
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_208, value_211)
                                _stmt_stack[-1].append(value_212)
                                local_t2p_l2204_b1cee2ea92_212 = value_212
                                _roots.scopes[-1].append(local_t2p_l2204_b1cee2ea92_212)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_214 = local_t2p_l2203_03124d8564_205
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = local_t2p_l2204_b1cee2ea92_212
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_215, value_217)
                                _stmt_stack[-1].append(value_218)
                                local_t2p_l2205_6b8e7f2aa9_218 = value_218
                                _roots.scopes[-1].append(local_t2p_l2205_6b8e7f2aa9_218)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_220 = local_t2p_l2205_6b8e7f2aa9_218
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = local_t2p_l2203_03124d8564_205
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = local_t2p_l2204_b1cee2ea92_212
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            with _roots.heap.scope_context:
                                try:
                                    value_226 = local_t2p_l2192_5d1ef80db9_5.get()
                                    value_227 = _Cell(value_226)
                                    value_228 = _Vector([value_227], 1)
                                    local_t2p_l2206_50b2a06aa9_228 = _roots.bind(_Cell(value_228))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_230 = _roots.keep(local_t2p_l2206_50b2a06aa9_228)
                                value_231 = value_230
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_221, value_223, value_225, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_201, value_202, value_235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_237 = local_t2p_l2193_ac1846a32d_7
                    value_238 = value_237
                _roots.operands[0].append(value_238)
                return value_238
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_17707____13343e9c28 = False
def fn_resource_0_mjs_t2p_call_17707____13343e9c28(state, local_t2p_l2405_4b627aeded_0, local_t2p_l2406_fa14c38769_1, local_t2p_l2407_7f7a6a023f_2, local_t2p_l2408_d4fd08d81c_3, local_t2p_l2409_3809eed3a7_4, local_t2p_l2410_073e2042a6_5):
    "Generated function: fn_resource_0_mjs_t2p_call_17707____13343e9c28"
    global _linked_fn_resource_0_mjs_t2p_call_17707____13343e9c28, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_17707____13343e9c28:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_17707____13343e9c28 = True
    with state._heap.frame(state, (local_t2p_l2405_4b627aeded_0, local_t2p_l2406_fa14c38769_1, local_t2p_l2407_7f7a6a023f_2, local_t2p_l2408_d4fd08d81c_3, local_t2p_l2409_3809eed3a7_4, local_t2p_l2410_073e2042a6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2405_4b627aeded_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2406_fa14c38769_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2410_073e2042a6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2407_7f7a6a023f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2408_d4fd08d81c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2410_073e2042a6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_17707____8af45310f8(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_fn_19928____1434ffcf64 = False
def fn_resource_0_mjs_t2p_fn_19928____1434ffcf64(state, local_t2p_l2820_10ff7550bc_0, local_t2p_l2821_4a8e970189_1, local_t2p_l2822_87e959a3f5_2, local_t2p_l2823_0fa3890b04_3, local_t2p_l2824_d54d396d1b_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_19928____1434ffcf64"
    global _linked_fn_resource_0_mjs_t2p_fn_19928____1434ffcf64, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_19928____1434ffcf64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_19928____1434ffcf64 = True
    with state._heap.frame(state, (local_t2p_l2820_10ff7550bc_0, local_t2p_l2821_4a8e970189_1, local_t2p_l2822_87e959a3f5_2, local_t2p_l2823_0fa3890b04_3, local_t2p_l2824_d54d396d1b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l2825_7f01bf7a72_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = _roots.keep(local_t2p_l2825_7f01bf7a72_6)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = local_t2p_l2821_4a8e970189_1.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("listeners")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_9, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l2825_7f01bf7a72_6)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2826_4d5ee6d41e_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l2826_4d5ee6d41e_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_24, value_25)
                        local_t2p_l2827_437ffdb266_26 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l2827_437ffdb266_26
                                            value_31 = value_30 >= 0.0
                                            value_32 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_32:
                                            break
                                        try:
                                            def value_33():
                                                nonlocal local_t2p_l2827_437ffdb266_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l2826_4d5ee6d41e_21.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l2827_437ffdb266_26
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l2828_43e9d7cc39_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l2828_43e9d7cc39_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l2828_43e9d7cc39_38
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_44 = _Vector([], 0)
                                                                local_t2p_l2829_46c3f3d9ea_44 = _roots.bind(_Cell(value_44))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_46 = _roots.keep(local_t2p_l2829_46c3f3d9ea_44)
                                                            value_47 = value_46
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell("listener")
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(True)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_48, value_49, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                            value_33()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_52():
                                                nonlocal local_t2p_l2827_437ffdb266_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_53 = local_t2p_l2826_4d5ee6d41e_21.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l2827_437ffdb266_26
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_54, value_57)
                                                    local_t2p_l2827_437ffdb266_26 = value_58
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_52()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_29:
                                if value_29.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2830_06e9b8a91d_58 = _roots.bind(_Cell(value_29.value))
                                        with _roots.heap.statement_context:
                                            value_60 = None
                                            try:
                                                try:
                                                    def value_62():
                                                        nonlocal local_t2p_l2827_437ffdb266_26
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l2826_4d5ee6d41e_21.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_64)
                                                    value_62()
                                                except _Thrown as value_61:
                                                    if value_61.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2831_ff698e289d_65 = _roots.bind(_Cell(value_61.value))
                                                    else:
                                                        raise
                                            except BaseException as value_61:
                                                value_60 = value_61
                                            if not isinstance(value_60, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_60):
                                                        pass
                                                except BaseException as value_61:
                                                    value_60 = value_61
                                            if value_60 is not None:
                                                raise value_60
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l2830_06e9b8a91d_58.get()
                                            _stmt_stack[-1].append(value_67)
                                            raise _Thrown("_exception_1aae260824799b", value_67, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_29:
                            value_28 = value_29
                        if not isinstance(value_28, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_28):
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l2826_4d5ee6d41e_21.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_29:
                                value_28 = value_29
                        if value_28 is not None:
                            raise value_28
            _stmt_stack.append([])
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_20251____c60531ddd2 = False
def fn_resource_0_mjs_t2p_method_20251____c60531ddd2(state, local_t2p_l2915_36d60b393e_0, local_t2p_l2916_b1498708fd_1, local_t2p_l2917_e0050da074_2, local_t2p_l2918_61dee35bd0_3):
    "Generated function: fn_resource_0_mjs_t2p_method_20251____c60531ddd2"
    global _linked_fn_resource_0_mjs_t2p_method_20251____c60531ddd2, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_20251____c60531ddd2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_20251____c60531ddd2 = True
    with state._heap.frame(state, (local_t2p_l2915_36d60b393e_0, local_t2p_l2916_b1498708fd_1, local_t2p_l2917_e0050da074_2, local_t2p_l2918_61dee35bd0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("dirty")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2919_b29aa9998b_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2919_b29aa9998b_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_9 = local_t2p_l2918_61dee35bd0_3.get()
                        local_t2p_l2920_82316b4fda_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2920_82316b4fda_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_11 = "flushScheduled"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        local_t2p_l2921_da523468e0_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2921_da523468e0_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_14 = False
                            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                            local_t2p_l2922_03dfb49f2b_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l2922_03dfb49f2b_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l2920_82316b4fda_9
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l2921_da523468e0_12
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l2922_03dfb49f2b_15
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(True)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_18, value_20, value_22, value_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_25 = local_t2p_l2922_03dfb49f2b_15
                        value_26 = value_25
                    value_27 = _roots.keep(value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2919_b29aa9998b_7
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l2923_ad271c2979_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = _roots.keep(local_t2p_l2923_ad271c2979_30)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l2918_61dee35bd0_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("dirty")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_33, value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l2923_ad271c2979_30)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = local_t2p_l2918_61dee35bd0_3.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("dirty")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l2924_edf74d251e_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l2924_edf74d251e_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l2924_edf74d251e_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "clear"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l2925_dc1e7ef6a5_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l2925_dc1e7ef6a5_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l2924_edf74d251e_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l2925_dc1e7ef6a5_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l2926_6ab9830b34_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l2926_6ab9830b34_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l2926_6ab9830b34_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2924_edf74d251e_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l2925_dc1e7ef6a5_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        try:
                            value_70 = _Vector([], 0)
                            local_t2p_l2927_e8a0277a4c_70 = _roots.bind(_Cell(value_70))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l2927_e8a0277a4c_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_65, value_67, value_69, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
            except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = local_t2p_l2919_b29aa9998b_7
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l2928_99ec78c52f_81 = _roots.bind(_Cell(value_81))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l2928_99ec78c52f_81.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(0.0)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_84, value_85)
                        local_t2p_l2929_f30514be7d_86 = value_86
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_88 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_90 = local_t2p_l2929_f30514be7d_86
                                            value_91 = value_90 >= 0.0
                                            value_92 = value_91
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_92:
                                            break
                                        try:
                                            def value_93():
                                                nonlocal local_t2p_l2929_f30514be7d_86
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l2928_99ec78c52f_81.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l2929_f30514be7d_86
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_95, value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        local_t2p_l2930_23167ebdff_98 = value_98
                                                        _roots.scopes[-1].append(local_t2p_l2930_23167ebdff_98)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_100 = _Vector([], 0)
                                                                        local_t2p_l2931_cfb537b207_100 = _roots.bind(_Cell(value_100))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_102 = _roots.keep(local_t2p_l2931_cfb537b207_100)
                                                                        value_103 = _Cell(value_102)
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = local_t2p_l2930_23167ebdff_98
                                                                        value_105 = _Cell(value_104)
                                                                        _stmt_stack[-1].append(value_105)
                                                                        value_106 = _Cell("listeners")
                                                                        _stmt_stack[-1].append(value_106)
                                                                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_105, value_106)
                                                                        _stmt_stack[-1].append(value_107)
                                                                        value_108 = _Cell(value_107)
                                                                        _stmt_stack[-1].append(value_108)
                                                                        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_103, value_108)
                                                                    value_110 = _roots.keep(local_t2p_l2931_cfb537b207_100)
                                                                    value_111 = value_110
                                                                value_112 = _Cell(value_111)
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_112)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = _Cell(value_113)
                                                                _stmt_stack[-1].append(value_114)
                                                                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_114)
                                                                _stmt_stack[-1].append(value_115)
                                                                local_t2p_l2932_cf62b6983c_115 = _roots.bind(_Cell(value_115))
                                                            with _roots.heap.statement_context:
                                                                value_117 = local_t2p_l2932_cf62b6983c_115.get()
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = _Cell(value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_118, value_119)
                                                                local_t2p_l2933_9b1cc9eca3_120 = value_120
                                                            with _roots.heap.statement_context:
                                                                value_122 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_124 = local_t2p_l2933_9b1cc9eca3_120
                                                                                    value_125 = value_124 >= 0.0
                                                                                    value_126 = value_125
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_126:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_127 = local_t2p_l2932_cf62b6983c_115.get()
                                                                                            _stmt_stack[-1].append(value_127)
                                                                                            value_128 = _Cell(value_127)
                                                                                            _stmt_stack[-1].append(value_128)
                                                                                            value_129 = local_t2p_l2933_9b1cc9eca3_120
                                                                                            value_130 = _Cell(value_129)
                                                                                            _stmt_stack[-1].append(value_130)
                                                                                            value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_128, value_130)
                                                                                            _stmt_stack[-1].append(value_131)
                                                                                            local_t2p_l2934_7e0236214c_131 = value_131
                                                                                            _roots.scopes[-1].append(local_t2p_l2934_7e0236214c_131)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_133 = local_t2p_l2934_7e0236214c_131
                                                                                            value_134 = _Cell(value_133)
                                                                                            _stmt_stack[-1].append(value_134)
                                                                                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                                            _stmt_stack[-1].append(value_135)
                                                                                            value_136 = _Cell(value_135)
                                                                                            _stmt_stack[-1].append(value_136)
                                                                                            def value_137():
                                                                                                nonlocal local_t2p_l2929_f30514be7d_86, local_t2p_l2933_9b1cc9eca3_120
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_138 = _Vector([], 0)
                                                                                                        local_t2p_l2935_618f3a027c_138 = _roots.bind(_Cell(value_138))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_140 = _roots.keep(local_t2p_l2935_618f3a027c_138)
                                                                                                    value_141 = value_140
                                                                                                return value_141
                                                                                            value_142 = _roots.keep(value_137())
                                                                                            value_143 = _Cell(value_142)
                                                                                            _stmt_stack[-1].append(value_143)
                                                                                            value_144 = _Cell("fn")
                                                                                            _stmt_stack[-1].append(value_144)
                                                                                            value_145 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_145)
                                                                                            value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_134, value_136, value_143, value_144, value_145)
                                                                                            _stmt_stack[-1].append(value_146)
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_147 = local_t2p_l2932_cf62b6983c_115.get()
                                                                                        _stmt_stack[-1].append(value_147)
                                                                                        value_148 = _Cell(value_147)
                                                                                        _stmt_stack[-1].append(value_148)
                                                                                        value_149 = local_t2p_l2933_9b1cc9eca3_120
                                                                                        value_150 = value_149 + 1.0
                                                                                        value_151 = _Cell(value_150)
                                                                                        _stmt_stack[-1].append(value_151)
                                                                                        value_152 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_148, value_151)
                                                                                        local_t2p_l2933_9b1cc9eca3_120 = value_152
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_123:
                                                                        if value_123.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l2936_ce54a83376_152 = _roots.bind(_Cell(value_123.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_154 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_156():
                                                                                                nonlocal local_t2p_l2929_f30514be7d_86, local_t2p_l2933_9b1cc9eca3_120
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_157 = local_t2p_l2932_cf62b6983c_115.get()
                                                                                                    _stmt_stack[-1].append(value_157)
                                                                                                    value_158 = _Cell(value_157)
                                                                                                    _stmt_stack[-1].append(value_158)
                                                                                                    value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_158)
                                                                                            value_156()
                                                                                        except _Thrown as value_155:
                                                                                            if value_155.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l2937_830ad60c4b_159 = _roots.bind(_Cell(value_155.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_155:
                                                                                        value_154 = value_155
                                                                                    if not isinstance(value_154, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_154):
                                                                                                pass
                                                                                        except BaseException as value_155:
                                                                                            value_154 = value_155
                                                                                    if value_154 is not None:
                                                                                        raise value_154
                                                                                with _roots.heap.statement_context:
                                                                                    value_161 = local_t2p_l2936_ce54a83376_152.get()
                                                                                    _stmt_stack[-1].append(value_161)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_161, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_123:
                                                                    value_122 = value_123
                                                                if not isinstance(value_122, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_122):
                                                                            with _roots.heap.statement_context:
                                                                                value_162 = local_t2p_l2932_cf62b6983c_115.get()
                                                                                _stmt_stack[-1].append(value_162)
                                                                                value_163 = _Cell(value_162)
                                                                                _stmt_stack[-1].append(value_163)
                                                                                value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_163)
                                                                    except BaseException as value_123:
                                                                        value_122 = value_123
                                                                if value_122 is not None:
                                                                    raise value_122
                                            value_93()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_165():
                                                nonlocal local_t2p_l2929_f30514be7d_86
                                                _stmt_stack.append([])
                                                try:
                                                    value_166 = local_t2p_l2928_99ec78c52f_81.get()
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = local_t2p_l2929_f30514be7d_86
                                                    value_169 = value_168 + 1.0
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_167, value_170)
                                                    local_t2p_l2929_f30514be7d_86 = value_171
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_165()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_89:
                                if value_89.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2938_2c4543433e_171 = _roots.bind(_Cell(value_89.value))
                                        with _roots.heap.statement_context:
                                            value_173 = None
                                            try:
                                                try:
                                                    def value_175():
                                                        nonlocal local_t2p_l2929_f30514be7d_86
                                                        with _roots.heap.statement_context:
                                                            value_176 = local_t2p_l2928_99ec78c52f_81.get()
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_177)
                                                    value_175()
                                                except _Thrown as value_174:
                                                    if value_174.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2939_cce6236fbd_178 = _roots.bind(_Cell(value_174.value))
                                                    else:
                                                        raise
                                            except BaseException as value_174:
                                                value_173 = value_174
                                            if not isinstance(value_173, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_173):
                                                        pass
                                                except BaseException as value_174:
                                                    value_173 = value_174
                                            if value_173 is not None:
                                                raise value_173
                                        _stmt_stack.append([])
                                        try:
                                            value_180 = local_t2p_l2938_2c4543433e_171.get()
                                            _stmt_stack[-1].append(value_180)
                                            raise _Thrown("_exception_1aae260824799b", value_180, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_89:
                            value_88 = value_89
                        if not isinstance(value_88, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_88):
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l2928_99ec78c52f_81.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_182)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_89:
                                value_88 = value_89
                        if value_88 is not None:
                            raise value_88
            _stmt_stack.append([])
            try:
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_184)
                raise _Return(value_184)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_25397____8e29746bf0 = False
def fn_resource_0_mjs_t2p_fn_25397____8e29746bf0(state, local_t2p_l3048_68c336cbfb_0, local_t2p_l3049_dcdd7e0113_1, local_t2p_l3050_86be4d9a3c_2, local_t2p_l3051_03092fd97d_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_25397____8e29746bf0"
    global _linked_fn_resource_0_mjs_t2p_fn_25397____8e29746bf0, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_25397____8e29746bf0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_25397____8e29746bf0 = True
    with state._heap.frame(state, (local_t2p_l3048_68c336cbfb_0, local_t2p_l3049_dcdd7e0113_1, local_t2p_l3050_86be4d9a3c_2, local_t2p_l3051_03092fd97d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l3048_68c336cbfb_0.get()
                        local_t2p_l3052_cdbf3e323d_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l3052_cdbf3e323d_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l3052_cdbf3e323d_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "getSnapshot"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l3053_64d5eaa8b0_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l3053_64d5eaa8b0_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l3052_cdbf3e323d_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l3053_64d5eaa8b0_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3054_2469e94537_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3054_2469e94537_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l3054_2469e94537_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l3052_cdbf3e323d_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l3053_64d5eaa8b0_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = _Vector([], 0)
                            local_t2p_l3055_d150929899_26 = _roots.bind(_Cell(value_26))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = _roots.keep(local_t2p_l3055_d150929899_26)
                        value_29 = value_28
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_21, value_23, value_25, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = value_31
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_28869____4b5862cce3 = False
def fn_resource_0_mjs_t2p_fn_28869____4b5862cce3(state, local_t2p_l3400_32e76cf25c_0, local_t2p_l3401_8f31919b13_1, local_t2p_l3402_2ace61ff1a_2, local_t2p_l3403_788eb3bf76_3, local_t2p_l3404_2dad1aeb62_4, local_t2p_l3405_f997643c6c_5, local_t2p_l3406_c12c44ca88_6, local_t2p_l3407_f5d51500ec_7, local_t2p_l3408_40c663f92a_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_28869____4b5862cce3"
    global _linked_fn_resource_0_mjs_t2p_fn_28869____4b5862cce3, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_28869____4b5862cce3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_28869____4b5862cce3 = True
    with state._heap.frame(state, (local_t2p_l3400_32e76cf25c_0, local_t2p_l3401_8f31919b13_1, local_t2p_l3402_2ace61ff1a_2, local_t2p_l3403_788eb3bf76_3, local_t2p_l3404_2dad1aeb62_4, local_t2p_l3405_f997643c6c_5, local_t2p_l3406_c12c44ca88_6, local_t2p_l3407_f5d51500ec_7, local_t2p_l3408_40c663f92a_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = 0.0
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_10,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l3400_32e76cf25c_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell("jsx")
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_15, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l3402_2ace61ff1a_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l3409_a6a836600f_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l3409_a6a836600f_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l3409_a6a836600f_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("name")
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l3406_c12c44ca88_6.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_29, value_30, value_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l3409_a6a836600f_26
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("inputProps")
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l3407_f5d51500ec_7.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_35, value_36, value_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l3409_a6a836600f_26
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("slots")
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = local_t2p_l3408_40c663f92a_8.get()
                                        local_t2p_l3410_43978669da_43 = value_43
                                        _roots.scopes[-1].append(local_t2p_l3410_43978669da_43)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_45 = local_t2p_l3410_43978669da_43
                                    value_46 = value_45.tag
                                    value_47 = value_46 == 0
                                    value_48 = value_47
                                    if not value_47:
                                        value_49 = local_t2p_l3410_43978669da_43
                                        value_50 = value_49.tag
                                        value_51 = value_50 == 1
                                        value_48 = value_51
                                    if value_48:
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_53)
                                        value_52 = value_53
                                    else:
                                        value_54 = local_t2p_l3410_43978669da_43
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell("slots")
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_55, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_52 = value_57
                                    value_58 = _roots.keep(value_52)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_41, value_42, value_59)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l3409_a6a836600f_26
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell("fallback")
                                _stmt_stack[-1].append(value_63)
                                with _roots.heap.scope_context:
                                    try:
                                        value_64 = local_t2p_l3408_40c663f92a_8.get()
                                        local_t2p_l3411_f8a4dfd30d_64 = value_64
                                        _roots.scopes[-1].append(local_t2p_l3411_f8a4dfd30d_64)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_66 = local_t2p_l3411_f8a4dfd30d_64
                                    value_67 = value_66.tag
                                    value_68 = value_67 == 0
                                    value_69 = value_68
                                    if not value_68:
                                        value_70 = local_t2p_l3411_f8a4dfd30d_64
                                        value_71 = value_70.tag
                                        value_72 = value_71 == 1
                                        value_69 = value_72
                                    if value_69:
                                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_74)
                                        value_73 = value_74
                                    else:
                                        value_75 = local_t2p_l3411_f8a4dfd30d_64
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell("fallback")
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_76, value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_73 = value_78
                                    value_79 = _roots.keep(value_73)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_62, value_63, value_80)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_82 = local_t2p_l3409_a6a836600f_26
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell("caller")
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l3401_8f31919b13_1.get()
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_83, value_84, value_86)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = local_t2p_l3409_a6a836600f_26
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _roots.keep(_Vector([value_25, value_90], 2))
                        local_t2p_l3412_b398baef69_91 = _roots.bind(_Cell(value_91))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_93 = _roots.keep(local_t2p_l3412_b398baef69_91)
                    value_94 = value_93
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(False)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_19, value_21, value_95, value_96, value_97)
                _stmt_stack[-1].append(value_98)
                _roots.operands[0].append(value_98)
                return value_98
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_29098____cd97cf6703 = False
def fn_resource_0_mjs_t2p_fn_29098____cd97cf6703(state, local_t2p_l3477_56ed6d0db1_0, local_t2p_l3478_580a49d891_1, local_t2p_l3479_a63f242e84_2, local_t2p_l3480_6338e68385_3, local_t2p_l3481_3b3fd71662_4, local_t2p_l3482_dd2b0a5e65_5, local_t2p_l3483_3c1bd7feed_6, local_t2p_l3484_e0dc724026_7, local_t2p_l3485_8a50f1b1b8_8, local_t2p_l3486_cfc5e0bb64_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_29098____cd97cf6703"
    global _linked_fn_resource_0_mjs_t2p_fn_29098____cd97cf6703, unit_05b0e11c6767, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_29098____cd97cf6703:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_29098____cd97cf6703 = True
    with state._heap.frame(state, (local_t2p_l3477_56ed6d0db1_0, local_t2p_l3478_580a49d891_1, local_t2p_l3479_a63f242e84_2, local_t2p_l3480_6338e68385_3, local_t2p_l3481_3b3fd71662_4, local_t2p_l3482_dd2b0a5e65_5, local_t2p_l3483_3c1bd7feed_6, local_t2p_l3484_e0dc724026_7, local_t2p_l3485_8a50f1b1b8_8, local_t2p_l3486_cfc5e0bb64_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("binding")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3487_0ae059df84_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3487_0ae059df84_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3487_0ae059df84_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3479_a63f242e84_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l3488_9ce0153910_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3488_9ce0153910_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3488_9ce0153910_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "get"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l3489_24a0ce6706_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l3489_24a0ce6706_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l3488_9ce0153910_19
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l3489_24a0ce6706_26
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l3490_7f184011bf_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l3490_7f184011bf_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l3490_7f184011bf_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l3488_9ce0153910_19
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l3489_24a0ce6706_26
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        try:
                            value_40 = local_t2p_l3486_cfc5e0bb64_9.get()
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_41], 1)
                            local_t2p_l3491_9855b17314_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l3491_9855b17314_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_35, value_37, value_39, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l3487_0ae059df84_13
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_54)
                value_56 = not (value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = _Cell("binding")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell("(key,owner,opts)=>{if(!host.isLive(entry))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`renderSlot('${key}') from a disposed registration`);const declared=entry.children?.[key];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is not declared by this entry's children`);if(declared.kind===`chain`)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is declared 'chain' — use renderSlotChain`);return(0,react_jsx_runtime.jsx)(SlotOutlet,{slotKey:key,ownerProps:owner,opts,declaredInline:declared.inline===true,moduleName:entry.module??``})}")
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(True)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l3477_56ed6d0db1_0.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l3478_580a49d891_1.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l3485_8a50f1b1b8_8.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l3486_cfc5e0bb64_9.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l3480_6338e68385_3.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    def value_76(capture0, capture1, capture2, capture3, capture4):
                                        def invoke(argument5, argument6, argument7, argument8):
                                            return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_29195____349490cb56(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                        def clone():
                                            value_77 = capture0.get()
                                            value_78 = _Cell(value_77)
                                            value_79 = capture1.get()
                                            value_80 = _Cell(value_79)
                                            value_81 = capture2.get()
                                            value_82 = _storage._copy_1aae260824799b(value_81, True)
                                            value_83 = _Cell(value_82)
                                            value_84 = capture3.get()
                                            value_85 = _storage._copy_1aae260824799b(value_84, True)
                                            value_86 = _Cell(value_85)
                                            value_87 = capture4.get()
                                            value_88 = _Cell(value_87)
                                            return value_76(value_78, value_80, value_83, value_86, value_88)
                                        return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_29195____349490cb56, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_29195____349490cb56), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_89 = _roots.keep(value_76(value_67, value_69, value_71, value_73, value_75))
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_61, value_62, value_63, value_64, value_65, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    local_t2p_l3492_880fc14f88_91 = value_91
                                    _roots.scopes[-1].append(local_t2p_l3492_880fc14f88_91)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l3487_0ae059df84_13
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l3492_880fc14f88_91
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_94, value_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_98 = local_t2p_l3492_880fc14f88_91
                                value_99 = value_98
                            value_100 = _roots.keep(value_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_101 = local_t2p_l3479_a63f242e84_2.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                _stmt_stack[-1].append(value_103)
                                local_t2p_l3493_074340d6d2_103 = value_103
                                _roots.scopes[-1].append(local_t2p_l3493_074340d6d2_103)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l3493_074340d6d2_103
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = "set"
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_107,))
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_106, value_109)
                                _stmt_stack[-1].append(value_110)
                                local_t2p_l3494_afe5863b8a_110 = value_110
                                _roots.scopes[-1].append(local_t2p_l3494_afe5863b8a_110)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l3493_074340d6d2_103
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l3494_afe5863b8a_110
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_113, value_115)
                                _stmt_stack[-1].append(value_116)
                                local_t2p_l3495_dbe1d9045a_116 = value_116
                                _roots.scopes[-1].append(local_t2p_l3495_dbe1d9045a_116)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = local_t2p_l3495_dbe1d9045a_116
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = local_t2p_l3493_074340d6d2_103
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l3494_afe5863b8a_110
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l3486_cfc5e0bb64_9.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l3487_0ae059df84_13
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _roots.keep(_Vector([value_125, value_129], 2))
                                    local_t2p_l3496_5edcf3939f_130 = _roots.bind(_Cell(value_130))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_132 = _roots.keep(local_t2p_l3496_5edcf3939f_130)
                                value_133 = value_132
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_119, value_121, value_123, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = value_135
                    except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l3487_0ae059df84_13
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                _stmt_stack[-1].append(value_139)
                _roots.operands[0].append(value_139)
                return value_139
            except (_Return, _Thrown) as _stmt_error:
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
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_140)
                return value_140
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_31928____f40ce0d69e = False
def fn_resource_0_mjs_t2p_call_31928____f40ce0d69e(state, local_t2p_l3630_e3c8b6b895_0, local_t2p_l3631_2d6d5712d1_1, local_t2p_l3632_317c808175_2, local_t2p_l3633_9c43504fba_3, local_t2p_l3634_6ed8cbc9bd_4, local_t2p_l3635_7c7cc2293b_5, local_t2p_l3636_373a0adb2b_6, local_t2p_l3637_d3a20ddc66_7, local_t2p_l3638_05e46f4345_8, local_t2p_l3639_baeb7dc082_9, local_t2p_l3640_513d6ca7bb_10):
    "Generated function: fn_resource_0_mjs_t2p_call_31928____f40ce0d69e"
    global _linked_fn_resource_0_mjs_t2p_call_31928____f40ce0d69e, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_31928____f40ce0d69e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_31928____f40ce0d69e = True
    with state._heap.frame(state, (local_t2p_l3630_e3c8b6b895_0, local_t2p_l3631_2d6d5712d1_1, local_t2p_l3632_317c808175_2, local_t2p_l3633_9c43504fba_3, local_t2p_l3634_6ed8cbc9bd_4, local_t2p_l3635_7c7cc2293b_5, local_t2p_l3636_373a0adb2b_6, local_t2p_l3637_d3a20ddc66_7, local_t2p_l3638_05e46f4345_8, local_t2p_l3639_baeb7dc082_9, local_t2p_l3640_513d6ca7bb_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3630_e3c8b6b895_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3631_2d6d5712d1_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3632_317c808175_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3633_9c43504fba_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3634_6ed8cbc9bd_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3635_7c7cc2293b_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3636_373a0adb2b_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3640_513d6ca7bb_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3637_d3a20ddc66_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3638_05e46f4345_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3640_513d6ca7bb_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3640_513d6ca7bb_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3640_513d6ca7bb_10.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(2.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_31928____49f45aa182(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41, value_46)
                _stmt_stack[-1].append(value_47)
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_42691____a3314eb85e = False
def fn_resource_0_mjs_t2p_call_42691____a3314eb85e(state, local_t2p_l4628_7964f47b48_0, local_t2p_l4629_e2fdf7b3a4_1, local_t2p_l4630_c02e3b214b_2, local_t2p_l4631_34048a956d_3, local_t2p_l4632_9cc0ac89df_4, local_t2p_l4633_d25f3fce18_5):
    "Generated function: fn_resource_0_mjs_t2p_call_42691____a3314eb85e"
    global _linked_fn_resource_0_mjs_t2p_call_42691____a3314eb85e, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_42691____a3314eb85e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_42691____a3314eb85e = True
    with state._heap.frame(state, (local_t2p_l4628_7964f47b48_0, local_t2p_l4629_e2fdf7b3a4_1, local_t2p_l4630_c02e3b214b_2, local_t2p_l4631_34048a956d_3, local_t2p_l4632_9cc0ac89df_4, local_t2p_l4633_d25f3fce18_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4628_7964f47b48_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4629_e2fdf7b3a4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4630_c02e3b214b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4631_34048a956d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4632_9cc0ac89df_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(3.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(4.0)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(5.0)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(6.0)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(7.0)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(8.0)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l4633_d25f3fce18_5.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(9.0)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_42691____4404f4447e(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28, value_33, value_38, value_43, value_48, value_53, value_58, value_63, value_68)
                _stmt_stack[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_54887____03b5675aaf = False
def fn_resource_0_mjs_t2p_call_54887____03b5675aaf(state, local_t2p_l5617_d3193b93c2_0, local_t2p_l5618_0131a2b505_1, local_t2p_l5619_50cc625eb5_2, local_t2p_l5620_24c232bedb_3, local_t2p_l5621_b8e019cf84_4, local_t2p_l5622_6bf3148915_5, local_t2p_l5623_1f38ab660c_6):
    "Generated function: fn_resource_0_mjs_t2p_call_54887____03b5675aaf"
    global _linked_fn_resource_0_mjs_t2p_call_54887____03b5675aaf, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_54887____03b5675aaf:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_54887____03b5675aaf = True
    with state._heap.frame(state, (local_t2p_l5617_d3193b93c2_0, local_t2p_l5618_0131a2b505_1, local_t2p_l5619_50cc625eb5_2, local_t2p_l5620_24c232bedb_3, local_t2p_l5621_b8e019cf84_4, local_t2p_l5622_6bf3148915_5, local_t2p_l5623_1f38ab660c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5617_d3193b93c2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5618_0131a2b505_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5619_50cc625eb5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5623_1f38ab660c_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5620_24c232bedb_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5621_b8e019cf84_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5623_1f38ab660c_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5623_1f38ab660c_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_54887____add8e62761(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_56678____83e78c8a6c = False
def fn_resource_0_mjs_t2p_fn_56678____83e78c8a6c(state, local_t2p_l5830_ee36f742b8_0, local_t2p_l5831_f3e7e7b334_1, local_t2p_l5832_782c15dc97_2, local_t2p_l5833_5abdc201ee_3, local_t2p_l5834_7ee352d972_4, local_t2p_l5835_fd032db84b_5, local_t2p_l5836_01c47a89cf_6, local_t2p_l5837_74888d1b07_7, local_t2p_l5838_e8c518ebb5_8, local_t2p_l5839_4cadc41739_9, local_t2p_l5840_022cf891bf_10, local_t2p_l5841_318bec945d_11):
    "Generated function: fn_resource_0_mjs_t2p_fn_56678____83e78c8a6c"
    global _linked_fn_resource_0_mjs_t2p_fn_56678____83e78c8a6c, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_56678____83e78c8a6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_56678____83e78c8a6c = True
    with state._heap.frame(state, (local_t2p_l5830_ee36f742b8_0, local_t2p_l5831_f3e7e7b334_1, local_t2p_l5832_782c15dc97_2, local_t2p_l5833_5abdc201ee_3, local_t2p_l5834_7ee352d972_4, local_t2p_l5835_fd032db84b_5, local_t2p_l5836_01c47a89cf_6, local_t2p_l5837_74888d1b07_7, local_t2p_l5838_e8c518ebb5_8, local_t2p_l5839_4cadc41739_9, local_t2p_l5840_022cf891bf_10, local_t2p_l5841_318bec945d_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("body")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l5842_43230ad2f1_15 = value_15
                _roots.scopes[-1].append(local_t2p_l5842_43230ad2f1_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l5842_43230ad2f1_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = 0.0
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_19,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l5830_ee36f742b8_0.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell("jsx")
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_24, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l5835_fd032db84b_5.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l5843_02872cac8e_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l5843_02872cac8e_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l5843_02872cac8e_35
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell("owner")
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l5840_022cf891bf_10.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_38, value_39, value_41)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l5843_02872cac8e_35
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("children")
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l5841_318bec945d_11.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_44, value_45, value_47)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = local_t2p_l5843_02872cac8e_35
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _roots.keep(_Vector([value_34, value_51], 2))
                        local_t2p_l5844_4336b60786_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l5844_4336b60786_52)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_28, value_30, value_56, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l5834_7ee352d972_4.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = 0.0
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_64,))
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_63, value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_70)
                if value_71:
                    value_73 = local_t2p_l5842_43230ad2f1_15
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_72 = value_75
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_76 = 0.0
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_76,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = local_t2p_l5830_ee36f742b8_0.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("jsx")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l5832_782c15dc97_2.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l5845_d958a9cfb4_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l5845_d958a9cfb4_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l5845_d958a9cfb4_92
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("data-plugin")
                                    _stmt_stack[-1].append(value_96)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_97 = local_t2p_l5833_5abdc201ee_3.get()
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _Cell(value_97)
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell("module")
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_98, value_99)
                                            _stmt_stack[-1].append(value_100)
                                            local_t2p_l5846_b8ca01a392_100 = value_100
                                            _roots.scopes[-1].append(local_t2p_l5846_b8ca01a392_100)
                                        value_102 = local_t2p_l5846_b8ca01a392_100
                                        value_103 = value_102.tag
                                        value_104 = value_103 == 0
                                        value_105 = value_104
                                        if not value_104:
                                            value_106 = local_t2p_l5846_b8ca01a392_100
                                            value_107 = value_106.tag
                                            value_108 = value_107 == 1
                                            value_105 = value_108
                                        if value_105:
                                            value_110 = ""
                                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_110,))
                                            _stmt_stack[-1].append(value_111)
                                            value_109 = value_111
                                        else:
                                            value_112 = local_t2p_l5846_b8ca01a392_100
                                            value_109 = value_112
                                        value_113 = _roots.keep(value_109)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_95, value_96, value_114)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l5845_d958a9cfb4_92
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("data-slot-children")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l5831_f3e7e7b334_1.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_117, value_118, value_120)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l5845_d958a9cfb4_92
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("style")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l5836_01c47a89cf_6.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_123, value_124, value_128)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l5845_d958a9cfb4_92
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("children")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = local_t2p_l5842_43230ad2f1_15
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_131, value_132, value_136)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_138 = local_t2p_l5845_d958a9cfb4_92
                                value_139 = value_138
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _roots.keep(_Vector([value_91, value_140], 2))
                            local_t2p_l5847_231e7e6068_141 = _roots.bind(_Cell(value_141))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_143 = _roots.keep(local_t2p_l5847_231e7e6068_141)
                        value_144 = value_143
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell("")
                    _stmt_stack[-1].append(value_146)
                    value_147 = _Cell(False)
                    _stmt_stack[-1].append(value_147)
                    value_148 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_85, value_87, value_145, value_146, value_147)
                    _stmt_stack[-1].append(value_148)
                    value_72 = value_148
                _roots.operands[0].append(value_72)
                return value_72
            except (_Return, _Thrown) as _stmt_error:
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
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_149)
                return value_149
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_59907____a095d447b9 = False
def fn_resource_0_mjs_t2p_fn_59907____a095d447b9(state, local_t2p_l6171_fb1e164b42_0, local_t2p_l6172_db3d04898b_1, local_t2p_l6173_d6c3a72da5_2, local_t2p_l6174_67ea602436_3, local_t2p_l6175_dbdda8ecfe_4, local_t2p_l6176_b12b6980a5_5, local_t2p_l6177_6cb3d8d440_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_59907____a095d447b9"
    global _linked_fn_resource_0_mjs_t2p_fn_59907____a095d447b9, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_59907____a095d447b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_59907____a095d447b9 = True
    with state._heap.frame(state, (local_t2p_l6171_fb1e164b42_0, local_t2p_l6172_db3d04898b_1, local_t2p_l6173_d6c3a72da5_2, local_t2p_l6174_67ea602436_3, local_t2p_l6175_dbdda8ecfe_4, local_t2p_l6176_b12b6980a5_5, local_t2p_l6177_6cb3d8d440_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6174_67ea602436_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_14 = 0.0
                                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_14,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = local_t2p_l6171_fb1e164b42_0.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell("jsx")
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_19, value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l6173_d6c3a72da5_2.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                        _stmt_stack[-1].append(value_30)
                                        local_t2p_l6178_ae8a41a5e0_30 = value_30
                                        _roots.scopes[-1].append(local_t2p_l6178_ae8a41a5e0_30)
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l6178_ae8a41a5e0_30
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell("data-plugin")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = ""
                                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_35,))
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_33, value_34, value_37)
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l6178_ae8a41a5e0_30
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell("data-slot-error")
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l6172_db3d04898b_1.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_40, value_41, value_43)
                                    value_45 = local_t2p_l6178_ae8a41a5e0_30
                                    value_46 = value_45
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _roots.keep(_Vector([value_29, value_47], 2))
                                local_t2p_l6179_b0d0bb147e_48 = _roots.bind(_Cell(value_48))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = _roots.keep(local_t2p_l6179_b0d0bb147e_48)
                            value_51 = value_50
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("")
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(False)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_23, value_25, value_52, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _roots.keep(_Vector([value_56], 1))
                        local_t2p_l6180_cb631eba25_57 = _roots.bind(_Cell(value_57))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l6180_cb631eba25_57)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("outlet")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_11, value_13, value_61, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_62052____5675f22102 = False
def fn_resource_0_mjs_t2p_call_62052____5675f22102(state, local_t2p_l6468_c106151eda_0, local_t2p_l6469_52d83c1bc0_1, local_t2p_l6470_803217f0b9_2, local_t2p_l6471_2916d79e77_3, local_t2p_l6472_8cf126c46f_4, local_t2p_l6473_a5468aa1f3_5, local_t2p_l6474_f125e3bfc6_6, local_t2p_l6475_a32d9f1cfa_7):
    "Generated function: fn_resource_0_mjs_t2p_call_62052____5675f22102"
    global _linked_fn_resource_0_mjs_t2p_call_62052____5675f22102, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_62052____5675f22102:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_62052____5675f22102 = True
    with state._heap.frame(state, (local_t2p_l6468_c106151eda_0, local_t2p_l6469_52d83c1bc0_1, local_t2p_l6470_803217f0b9_2, local_t2p_l6471_2916d79e77_3, local_t2p_l6472_8cf126c46f_4, local_t2p_l6473_a5468aa1f3_5, local_t2p_l6474_f125e3bfc6_6, local_t2p_l6475_a32d9f1cfa_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l6468_c106151eda_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6469_52d83c1bc0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6470_803217f0b9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6471_2916d79e77_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6475_a32d9f1cfa_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6472_8cf126c46f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6473_a5468aa1f3_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6475_a32d9f1cfa_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_62052____17b3b2a147(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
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

_linked_fn_resource_0_mjs_t2p_fn_61883____cf4aac9573 = False
def fn_resource_0_mjs_t2p_fn_61883____cf4aac9573(state, local_t2p_l6476_3753b8db96_0, local_t2p_l6477_8cccad2d86_1, local_t2p_l6478_f6d1d51e72_2, local_t2p_l6479_61a33ac381_3, local_t2p_l6480_45b1fd2c49_4, local_t2p_l6481_e8d9aa8d9d_5, local_t2p_l6482_08b294478d_6, local_t2p_l6483_05606bb492_7, local_t2p_l6484_77e93202fc_8, local_t2p_l6485_30737ed228_9, local_t2p_l6486_7bebc4b6b4_10, local_t2p_l6487_cf02ae708c_11):
    "Generated function: fn_resource_0_mjs_t2p_fn_61883____cf4aac9573"
    global _linked_fn_resource_0_mjs_t2p_fn_61883____cf4aac9573, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_61883____cf4aac9573:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_61883____cf4aac9573 = True
    with state._heap.frame(state, (local_t2p_l6476_3753b8db96_0, local_t2p_l6477_8cccad2d86_1, local_t2p_l6478_f6d1d51e72_2, local_t2p_l6479_61a33ac381_3, local_t2p_l6480_45b1fd2c49_4, local_t2p_l6481_e8d9aa8d9d_5, local_t2p_l6482_08b294478d_6, local_t2p_l6483_05606bb492_7, local_t2p_l6484_77e93202fc_8, local_t2p_l6485_30737ed228_9, local_t2p_l6486_7bebc4b6b4_10, local_t2p_l6487_cf02ae708c_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l6487_cf02ae708c_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l6488_453b925a86_15 = value_15
                _roots.scopes[-1].append(local_t2p_l6488_453b925a86_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l6488_453b925a86_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("slotKey")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l6489_aed169b01d_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l6488_453b925a86_15
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("anchor")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l6490_8b7e95dee0_25 = value_25
                _roots.scopes[-1].append(local_t2p_l6490_8b7e95dee0_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l6488_453b925a86_15
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("entry")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l6491_9ebcab9aac_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l6488_453b925a86_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("owner")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l6492_d2ed868afe_35 = _roots.bind(_Cell(value_35))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l6488_453b925a86_15
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("slotInjected")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l6493_2eae37dbf2_40 = _roots.bind(_Cell(value_40))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l6488_453b925a86_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("hookContext")
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l6494_f75bec2064_45 = _roots.bind(_Cell(value_45))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l6488_453b925a86_15
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("hasHookContext")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l6495_b297d3fd85_50 = _roots.bind(_Cell(value_50))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l6488_453b925a86_15
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("abdicate")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l6496_9dad4dc7c3_55 = value_55
                _roots.scopes[-1].append(local_t2p_l6496_9dad4dc7c3_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l6488_453b925a86_15
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("scope")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l6497_fbc2cbeba4_60 = value_60
                _roots.scopes[-1].append(local_t2p_l6497_fbc2cbeba4_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = _Cell("host")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l6498_5288e50974_64 = value_64
                _roots.scopes[-1].append(local_t2p_l6498_5288e50974_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = _Cell("onEntryError")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(False)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l6499_a1772f2ae1_68 = value_68
                _roots.scopes[-1].append(local_t2p_l6499_a1772f2ae1_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l6498_5288e50974_64
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l6478_f6d1d51e72_2.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                with _roots.heap.scope_context:
                    try:
                        value_78 = _Vector([], 0)
                        local_t2p_l6500_4da4dcbf62_78 = _roots.bind(_Cell(value_78))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l6500_4da4dcbf62_78)
                    value_81 = value_80
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("useHost")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_75, value_77, value_82, value_83, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l6499_a1772f2ae1_68
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                with _roots.heap.scope_context:
                    try:
                        value_90 = 0.0
                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_90,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = local_t2p_l6476_3753b8db96_0.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell("useCallback")
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_95, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_102 = _Cell("")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(1.0)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("error=>{host.reportEntryError(slotKey,entry,error,{abdicate})}")
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(False)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(True)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l6489_aed169b01d_20.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l6491_9ebcab9aac_30.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l6496_9dad4dc7c3_55
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l6498_5288e50974_64
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        def value_115(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6, argument7):
                                return fn_resource_0_mjs_t2p_call_62052____5675f22102(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                            def clone():
                                value_116 = capture0.get()
                                value_117 = _storage._copy_1aae260824799b(value_116, True)
                                value_118 = _Cell(value_117)
                                value_119 = capture1.get()
                                value_120 = _storage._copy_1aae260824799b(value_119, True)
                                value_121 = _Cell(value_120)
                                value_122 = capture2.get()
                                value_123 = _storage._copy_1aae260824799b(value_122, True)
                                value_124 = _Cell(value_123)
                                value_125 = capture3.get()
                                value_126 = _Cell(value_125)
                                return value_115(value_118, value_121, value_124, value_126)
                            return _Function(fn_resource_0_mjs_t2p_call_62052____5675f22102, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_62052____5675f22102), (state, capture0, capture1, capture2, capture3,))
                        value_127 = _roots.keep(value_115(value_108, value_110, value_112, value_114))
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_102, value_103, value_104, value_105, value_106, value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l6496_9dad4dc7c3_55
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = local_t2p_l6491_9ebcab9aac_30.get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l6498_5288e50974_64
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l6489_aed169b01d_20.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _roots.keep(_Vector([value_132, value_134, value_138, value_140], 4))
                                local_t2p_l6501_d4d836b942_141 = _roots.bind(_Cell(value_141))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l6501_d4d836b942_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _roots.keep(_Vector([value_130, value_147], 2))
                        local_t2p_l6502_4435c1dfc1_148 = _roots.bind(_Cell(value_148))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_150 = _roots.keep(local_t2p_l6502_4435c1dfc1_148)
                    value_151 = value_150
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(False)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_99, value_101, value_152, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_156)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_158 = local_t2p_l6497_fbc2cbeba4_60
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = "session"
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_160,))
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_159, value_162)
                value_164 = value_163
                value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_164,))
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_166)
                if value_167:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_168 = 0.0
                                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_168,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_170 = local_t2p_l6477_8cccad2d86_1.get()
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell("jsx")
                            _stmt_stack[-1].append(value_174)
                            value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_173, value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = value_175
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_180 = local_t2p_l6482_08b294478d_6.get()
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_184 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                        _stmt_stack[-1].append(value_184)
                                        local_t2p_l6503_56c868aba6_184 = value_184
                                        _roots.scopes[-1].append(local_t2p_l6503_56c868aba6_184)
                                    with _roots.heap.statement_context:
                                        value_186 = local_t2p_l6503_56c868aba6_184
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = _Cell("slotKey")
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = local_t2p_l6489_aed169b01d_20.get()
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = _Cell(value_189)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_187, value_188, value_190)
                                    with _roots.heap.statement_context:
                                        value_192 = local_t2p_l6503_56c868aba6_184
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = _Cell("anchor")
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l6490_8b7e95dee0_25
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_193, value_194, value_196)
                                    with _roots.heap.statement_context:
                                        value_198 = local_t2p_l6503_56c868aba6_184
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = _Cell("entry")
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = local_t2p_l6491_9ebcab9aac_30.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_199, value_200, value_202)
                                    with _roots.heap.statement_context:
                                        value_204 = local_t2p_l6503_56c868aba6_184
                                        value_205 = _Cell(value_204)
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = _Cell("ownerProps")
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = local_t2p_l6492_d2ed868afe_35.get()
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = _Cell(value_207)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_205, value_206, value_208)
                                    with _roots.heap.statement_context:
                                        value_210 = local_t2p_l6503_56c868aba6_184
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell("slotInjected")
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = local_t2p_l6493_2eae37dbf2_40.get()
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = _Cell(value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_211, value_212, value_214)
                                    with _roots.heap.statement_context:
                                        value_216 = local_t2p_l6503_56c868aba6_184
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _Cell("hookContext")
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = local_t2p_l6494_f75bec2064_45.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_217, value_218, value_220)
                                    with _roots.heap.statement_context:
                                        value_222 = local_t2p_l6503_56c868aba6_184
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell("hasHookContext")
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = local_t2p_l6495_b297d3fd85_50.get()
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_223, value_224, value_226)
                                    with _roots.heap.statement_context:
                                        value_228 = local_t2p_l6503_56c868aba6_184
                                        value_229 = _Cell(value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell("onEntryError")
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = local_t2p_l6499_a1772f2ae1_68
                                        value_232 = _Cell(value_231)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = _Cell(value_233)
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_229, value_230, value_234)
                                    value_236 = local_t2p_l6503_56c868aba6_184
                                    value_237 = value_236
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                value_239 = _roots.keep(_Vector([value_183, value_238], 2))
                                local_t2p_l6504_2273969472_239 = _roots.bind(_Cell(value_239))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_241 = _roots.keep(local_t2p_l6504_2273969472_239)
                            value_242 = value_241
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(False)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_177, value_179, value_243, value_244, value_245)
                        _stmt_stack[-1].append(value_246)
                        _roots.operands[0].append(value_246)
                        return value_246
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_247 = 0.0
                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_247,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_249 = local_t2p_l6477_8cccad2d86_1.get()
                    _stmt_stack[-1].append(value_249)
                    value_250 = _Cell(value_249)
                    _stmt_stack[-1].append(value_250)
                    value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = _Cell(value_251)
                    _stmt_stack[-1].append(value_252)
                    value_253 = _Cell("jsx")
                    _stmt_stack[-1].append(value_253)
                    value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_252, value_253)
                    _stmt_stack[-1].append(value_254)
                    value_255 = value_254
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_259 = local_t2p_l6479_61a33ac381_3.get()
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_263)
                                local_t2p_l6505_60d6a56442_263 = value_263
                                _roots.scopes[-1].append(local_t2p_l6505_60d6a56442_263)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_265 = local_t2p_l6505_60d6a56442_263
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell("slotKey")
                                _stmt_stack[-1].append(value_267)
                                value_268 = local_t2p_l6489_aed169b01d_20.get()
                                _stmt_stack[-1].append(value_268)
                                value_269 = _Cell(value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_266, value_267, value_269)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_271 = local_t2p_l6505_60d6a56442_263
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell("anchor")
                                _stmt_stack[-1].append(value_273)
                                value_274 = local_t2p_l6490_8b7e95dee0_25
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_272, value_273, value_275)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_277 = local_t2p_l6505_60d6a56442_263
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell("onEntryError")
                                _stmt_stack[-1].append(value_279)
                                value_280 = local_t2p_l6499_a1772f2ae1_68
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281)
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_278, value_279, value_283)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_285 = local_t2p_l6505_60d6a56442_263
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell("children")
                                _stmt_stack[-1].append(value_287)
                                value_288 = local_t2p_l6497_fbc2cbeba4_60
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = "session-maybe"
                                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_290,))
                                _stmt_stack[-1].append(value_291)
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_289, value_292)
                                value_294 = value_293
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_294,))
                                _stmt_stack[-1].append(value_295)
                                value_296 = _Cell(value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_296)
                                if value_297:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_299 = 0.0
                                            value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_299,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_301 = local_t2p_l6477_8cccad2d86_1.get()
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = _Cell(value_301)
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302)
                                        _stmt_stack[-1].append(value_303)
                                        value_304 = _Cell(value_303)
                                        _stmt_stack[-1].append(value_304)
                                        value_305 = _Cell("jsx")
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_304, value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = value_306
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_311 = local_t2p_l6480_45b1fd2c49_4.get()
                                            _stmt_stack[-1].append(value_311)
                                            value_312 = _Cell(value_311)
                                            _stmt_stack[-1].append(value_312)
                                            value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                                            _stmt_stack[-1].append(value_313)
                                            value_314 = _Cell(value_313)
                                            _stmt_stack[-1].append(value_314)
                                            def value_315():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_316 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_316)
                                                        local_t2p_l6506_c2756ad14e_316 = value_316
                                                        _roots.scopes[-1].append(local_t2p_l6506_c2756ad14e_316)
                                                    with _roots.heap.statement_context:
                                                        value_318 = local_t2p_l6506_c2756ad14e_316
                                                        value_319 = _Cell(value_318)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = _Cell("entry")
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = local_t2p_l6491_9ebcab9aac_30.get()
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_319, value_320, value_322)
                                                    with _roots.heap.statement_context:
                                                        value_324 = local_t2p_l6506_c2756ad14e_316
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = _Cell("ownerProps")
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = local_t2p_l6492_d2ed868afe_35.get()
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell(value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_325, value_326, value_328)
                                                    with _roots.heap.statement_context:
                                                        value_330 = local_t2p_l6506_c2756ad14e_316
                                                        value_331 = _Cell(value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = _Cell("slotKey")
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = local_t2p_l6489_aed169b01d_20.get()
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = _Cell(value_333)
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_331, value_332, value_334)
                                                    with _roots.heap.statement_context:
                                                        value_336 = local_t2p_l6506_c2756ad14e_316
                                                        value_337 = _Cell(value_336)
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = _Cell("slotInjected")
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = local_t2p_l6493_2eae37dbf2_40.get()
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = _Cell(value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_337, value_338, value_340)
                                                    with _roots.heap.statement_context:
                                                        value_342 = local_t2p_l6506_c2756ad14e_316
                                                        value_343 = _Cell(value_342)
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = _Cell("hookContext")
                                                        _stmt_stack[-1].append(value_344)
                                                        value_345 = local_t2p_l6494_f75bec2064_45.get()
                                                        _stmt_stack[-1].append(value_345)
                                                        value_346 = _Cell(value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_343, value_344, value_346)
                                                    with _roots.heap.statement_context:
                                                        value_348 = local_t2p_l6506_c2756ad14e_316
                                                        value_349 = _Cell(value_348)
                                                        _stmt_stack[-1].append(value_349)
                                                        value_350 = _Cell("hasHookContext")
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = local_t2p_l6495_b297d3fd85_50.get()
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = _Cell(value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        value_353 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_349, value_350, value_352)
                                                    value_354 = local_t2p_l6506_c2756ad14e_316
                                                    value_355 = value_354
                                                return value_355
                                            value_356 = _roots.keep(value_315())
                                            value_357 = _Cell(value_356)
                                            _stmt_stack[-1].append(value_357)
                                            value_358 = _roots.keep(_Vector([value_314, value_357], 2))
                                            local_t2p_l6507_9b8ef28dda_358 = _roots.bind(_Cell(value_358))
                                        value_360 = _roots.keep(local_t2p_l6507_9b8ef28dda_358)
                                        value_361 = value_360
                                    value_362 = _Cell(value_361)
                                    _stmt_stack[-1].append(value_362)
                                    value_363 = _Cell("")
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = _Cell(False)
                                    _stmt_stack[-1].append(value_364)
                                    value_365 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_308, value_310, value_362, value_363, value_364)
                                    _stmt_stack[-1].append(value_365)
                                    value_298 = value_365
                                else:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_366 = 0.0
                                            value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_366,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_368 = local_t2p_l6477_8cccad2d86_1.get()
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = _Cell(value_368)
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_369)
                                        _stmt_stack[-1].append(value_370)
                                        value_371 = _Cell(value_370)
                                        _stmt_stack[-1].append(value_371)
                                        value_372 = _Cell("jsx")
                                        _stmt_stack[-1].append(value_372)
                                        value_373 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_371, value_372)
                                        _stmt_stack[-1].append(value_373)
                                        value_374 = value_373
                                    value_375 = _Cell(value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _Cell(value_376)
                                    _stmt_stack[-1].append(value_377)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_378 = local_t2p_l6481_e8d9aa8d9d_5.get()
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = _Cell(value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_379)
                                            _stmt_stack[-1].append(value_380)
                                            value_381 = _Cell(value_380)
                                            _stmt_stack[-1].append(value_381)
                                            def value_382():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_383 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_383)
                                                        local_t2p_l6508_4bc0603350_383 = value_383
                                                        _roots.scopes[-1].append(local_t2p_l6508_4bc0603350_383)
                                                    with _roots.heap.statement_context:
                                                        value_385 = local_t2p_l6508_4bc0603350_383
                                                        value_386 = _Cell(value_385)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = _Cell("entry")
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = local_t2p_l6491_9ebcab9aac_30.get()
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = _Cell(value_388)
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_386, value_387, value_389)
                                                    with _roots.heap.statement_context:
                                                        value_391 = local_t2p_l6508_4bc0603350_383
                                                        value_392 = _Cell(value_391)
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = _Cell("ownerProps")
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = local_t2p_l6492_d2ed868afe_35.get()
                                                        _stmt_stack[-1].append(value_394)
                                                        value_395 = _Cell(value_394)
                                                        _stmt_stack[-1].append(value_395)
                                                        value_396 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_392, value_393, value_395)
                                                    with _roots.heap.statement_context:
                                                        value_397 = local_t2p_l6508_4bc0603350_383
                                                        value_398 = _Cell(value_397)
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = _Cell("slotKey")
                                                        _stmt_stack[-1].append(value_399)
                                                        value_400 = local_t2p_l6489_aed169b01d_20.get()
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = _Cell(value_400)
                                                        _stmt_stack[-1].append(value_401)
                                                        value_402 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_398, value_399, value_401)
                                                    with _roots.heap.statement_context:
                                                        value_403 = local_t2p_l6508_4bc0603350_383
                                                        value_404 = _Cell(value_403)
                                                        _stmt_stack[-1].append(value_404)
                                                        value_405 = _Cell("slotInjected")
                                                        _stmt_stack[-1].append(value_405)
                                                        value_406 = local_t2p_l6493_2eae37dbf2_40.get()
                                                        _stmt_stack[-1].append(value_406)
                                                        value_407 = _Cell(value_406)
                                                        _stmt_stack[-1].append(value_407)
                                                        value_408 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_404, value_405, value_407)
                                                    with _roots.heap.statement_context:
                                                        value_409 = local_t2p_l6508_4bc0603350_383
                                                        value_410 = _Cell(value_409)
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = _Cell("hookContext")
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = local_t2p_l6494_f75bec2064_45.get()
                                                        _stmt_stack[-1].append(value_412)
                                                        value_413 = _Cell(value_412)
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_410, value_411, value_413)
                                                    with _roots.heap.statement_context:
                                                        value_415 = local_t2p_l6508_4bc0603350_383
                                                        value_416 = _Cell(value_415)
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = _Cell("hasHookContext")
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = local_t2p_l6495_b297d3fd85_50.get()
                                                        _stmt_stack[-1].append(value_418)
                                                        value_419 = _Cell(value_418)
                                                        _stmt_stack[-1].append(value_419)
                                                        value_420 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_416, value_417, value_419)
                                                    value_421 = local_t2p_l6508_4bc0603350_383
                                                    value_422 = value_421
                                                return value_422
                                            value_423 = _roots.keep(value_382())
                                            value_424 = _Cell(value_423)
                                            _stmt_stack[-1].append(value_424)
                                            value_425 = _roots.keep(_Vector([value_381, value_424], 2))
                                            local_t2p_l6509_644764e5f6_425 = _roots.bind(_Cell(value_425))
                                        value_427 = _roots.keep(local_t2p_l6509_644764e5f6_425)
                                        value_428 = value_427
                                    value_429 = _Cell(value_428)
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = _Cell("")
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = _Cell(False)
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_375, value_377, value_429, value_430, value_431)
                                    _stmt_stack[-1].append(value_432)
                                    value_298 = value_432
                                value_433 = _Cell(value_298)
                                _stmt_stack[-1].append(value_433)
                                value_434 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_286, value_287, value_433)
                            value_435 = local_t2p_l6505_60d6a56442_263
                            value_436 = value_435
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _roots.keep(_Vector([value_262, value_437], 2))
                        local_t2p_l6510_8f253158b7_438 = _roots.bind(_Cell(value_438))
                    value_440 = _roots.keep(local_t2p_l6510_8f253158b7_438)
                    value_441 = value_440
                value_442 = _Cell(value_441)
                _stmt_stack[-1].append(value_442)
                value_443 = _Cell("")
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell(False)
                _stmt_stack[-1].append(value_444)
                value_445 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_256, value_258, value_442, value_443, value_444)
                _stmt_stack[-1].append(value_445)
                _roots.operands[0].append(value_445)
                return value_445
            try:
                value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_446)
                return value_446
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_63216____c023981fb1 = False
def fn_resource_0_mjs_t2p_fn_63216____c023981fb1(state, local_t2p_l6564_95eff74d71_0, local_t2p_l6565_6888ebfed5_1, local_t2p_l6566_5b81dd0497_2, local_t2p_l6567_6e3162f63c_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_63216____c023981fb1"
    global _linked_fn_resource_0_mjs_t2p_fn_63216____c023981fb1, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_63216____c023981fb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_63216____c023981fb1 = True
    with state._heap.frame(state, (local_t2p_l6564_95eff74d71_0, local_t2p_l6565_6888ebfed5_1, local_t2p_l6566_5b81dd0497_2, local_t2p_l6567_6e3162f63c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l6564_95eff74d71_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l6568_319934f613_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l6568_319934f613_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l6568_319934f613_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "getVersion"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l6569_33e52f9f5d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l6569_33e52f9f5d_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l6568_319934f613_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l6569_33e52f9f5d_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l6570_ef6a40b465_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l6570_ef6a40b465_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l6570_ef6a40b465_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l6568_319934f613_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6569_33e52f9f5d_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = "root"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l6571_897328f847_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l6571_897328f847_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_63907____a2da059283 = False
def fn_resource_0_mjs_t2p_fn_63907____a2da059283(state, local_t2p_l6626_321d13c9ec_0, local_t2p_l6627_e6ec1351c5_1, local_t2p_l6628_0c0c57ada7_2, local_t2p_l6629_aa00f124e4_3, local_t2p_l6630_327dc096d0_4, local_t2p_l6631_25d184094d_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_63907____a2da059283"
    global _linked_fn_resource_0_mjs_t2p_fn_63907____a2da059283, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_63907____a2da059283:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_63907____a2da059283 = True
    with state._heap.frame(state, (local_t2p_l6626_321d13c9ec_0, local_t2p_l6627_e6ec1351c5_1, local_t2p_l6628_0c0c57ada7_2, local_t2p_l6629_aa00f124e4_3, local_t2p_l6630_327dc096d0_4, local_t2p_l6631_25d184094d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l6627_e6ec1351c5_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l6632_eb0fd42407_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l6632_eb0fd42407_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l6632_eb0fd42407_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "reportEntryError"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l6633_5dc962b70f_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l6633_5dc962b70f_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l6632_eb0fd42407_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6633_5dc962b70f_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l6634_edf577b3a3_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l6634_edf577b3a3_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l6634_edf577b3a3_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6632_eb0fd42407_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6633_5dc962b70f_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = "root"
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l6626_321d13c9ec_0.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l6631_25d184094d_5.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l6635_109bdacd54_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l6635_109bdacd54_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l6635_109bdacd54_37
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell("abdicate")
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = True
                                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_42,))
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_40, value_41, value_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l6635_109bdacd54_37
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_32, value_34, value_36, value_48], 4))
                            local_t2p_l6636_1ddbc12240_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l6636_1ddbc12240_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_64178____fa52a2d643 = False
def fn_resource_0_mjs_t2p_call_64178____fa52a2d643(state, local_t2p_l6694_e27c559b41_0, local_t2p_l6695_8aa007aaf4_1, local_t2p_l6696_d76fa28eb7_2, local_t2p_l6697_ad0359b3fb_3, local_t2p_l6698_9dca06a8aa_4, local_t2p_l6699_2ade193668_5, local_t2p_l6700_e1f23c1dec_6, local_t2p_l6701_b3ea44cd86_7, local_t2p_l6702_e989d83d40_8):
    "Generated function: fn_resource_0_mjs_t2p_call_64178____fa52a2d643"
    global _linked_fn_resource_0_mjs_t2p_call_64178____fa52a2d643, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_64178____fa52a2d643:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_64178____fa52a2d643 = True
    with state._heap.frame(state, (local_t2p_l6694_e27c559b41_0, local_t2p_l6695_8aa007aaf4_1, local_t2p_l6696_d76fa28eb7_2, local_t2p_l6697_ad0359b3fb_3, local_t2p_l6698_9dca06a8aa_4, local_t2p_l6699_2ade193668_5, local_t2p_l6700_e1f23c1dec_6, local_t2p_l6701_b3ea44cd86_7, local_t2p_l6702_e989d83d40_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l6694_e27c559b41_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6695_8aa007aaf4_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6696_d76fa28eb7_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6697_ad0359b3fb_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6698_9dca06a8aa_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l6702_e989d83d40_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6699_2ade193668_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l6700_e1f23c1dec_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l6701_b3ea44cd86_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l6702_e989d83d40_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(0.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6702_e989d83d40_8.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(1.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_64178____0fff40e259(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_32, value_37)
                _stmt_stack[-1].append(value_38)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_77023____6ba8b15a92 = False
def fn_resource_0_mjs_t2p_call_77023____6ba8b15a92(state, local_t2p_l6931_0e41ee909d_0, local_t2p_l6932_f92e1c0101_1, local_t2p_l6933_342398d4c0_2, local_t2p_l6934_8b77bc8877_3, local_t2p_l6935_88d952c5c5_4, local_t2p_l6936_46ca3a9036_5):
    "Generated function: fn_resource_0_mjs_t2p_call_77023____6ba8b15a92"
    global _linked_fn_resource_0_mjs_t2p_call_77023____6ba8b15a92, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_77023____6ba8b15a92:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_77023____6ba8b15a92 = True
    with state._heap.frame(state, (local_t2p_l6931_0e41ee909d_0, local_t2p_l6932_f92e1c0101_1, local_t2p_l6933_342398d4c0_2, local_t2p_l6934_8b77bc8877_3, local_t2p_l6935_88d952c5c5_4, local_t2p_l6936_46ca3a9036_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6931_0e41ee909d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6932_f92e1c0101_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6936_46ca3a9036_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6933_342398d4c0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6934_8b77bc8877_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6936_46ca3a9036_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_77023____b0d354baf5(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_78000____0662f30cc5 = False
def fn_resource_0_mjs_t2p_call_78000____0662f30cc5(state, local_t2p_l7103_b4ea0d9b42_0, local_t2p_l7104_7df9cbe997_1, local_t2p_l7105_fb6c07b17f_2, local_t2p_l7106_fef015c9d7_3, local_t2p_l7107_13f55b085a_4):
    "Generated function: fn_resource_0_mjs_t2p_call_78000____0662f30cc5"
    global _linked_fn_resource_0_mjs_t2p_call_78000____0662f30cc5, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_78000____0662f30cc5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_78000____0662f30cc5 = True
    with state._heap.frame(state, (local_t2p_l7103_b4ea0d9b42_0, local_t2p_l7104_7df9cbe997_1, local_t2p_l7105_fb6c07b17f_2, local_t2p_l7106_fef015c9d7_3, local_t2p_l7107_13f55b085a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7103_b4ea0d9b42_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7107_13f55b085a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7104_7df9cbe997_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7105_fb6c07b17f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7106_fef015c9d7_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7107_13f55b085a_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_78000____9de40891ba(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_resource_0_mjs_t2p_fn_78629____38f7cfca86 = False
def fn_resource_0_mjs_t2p_fn_78629____38f7cfca86(state, local_t2p_l7119_79fa7df389_0, local_t2p_l7120_64bbfde737_1, local_t2p_l7121_38af7748f8_2, local_t2p_l7122_31516f33cc_3, local_t2p_l7123_4a16e8de32_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_78629____38f7cfca86"
    global _linked_fn_resource_0_mjs_t2p_fn_78629____38f7cfca86, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_78629____38f7cfca86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_78629____38f7cfca86 = True
    with state._heap.frame(state, (local_t2p_l7119_79fa7df389_0, local_t2p_l7120_64bbfde737_1, local_t2p_l7121_38af7748f8_2, local_t2p_l7122_31516f33cc_3, local_t2p_l7123_4a16e8de32_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("result")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7124_9f20be127c_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l7124_9f20be127c_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "\""
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_16 = local_t2p_l7123_4a16e8de32_4.get()
                                local_t2p_l7125_759f156c21_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l7125_759f156c21_16)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l7125_759f156c21_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = "toWellFormed"
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l7126_2416c2cc89_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l7126_2416c2cc89_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l7125_759f156c21_16
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l7126_2416c2cc89_23
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_26, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l7127_cfdbdd42f9_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l7127_cfdbdd42f9_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = local_t2p_l7127_cfdbdd42f9_29
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l7125_759f156c21_16
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l7126_2416c2cc89_23
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = _Vector([], 0)
                                    local_t2p_l7128_18e3346238_37 = _roots.bind(_Cell(value_37))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = _roots.keep(local_t2p_l7128_18e3346238_37)
                                value_40 = value_39
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_32, value_34, value_36, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l7129_7b562e78c6_45 = _roots.bind(_Cell(value_45))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l7129_7b562e78c6_45.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(0.0)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_48, value_49)
                        local_t2p_l7130_49ca8705f0_50 = value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_54 = local_t2p_l7130_49ca8705f0_50
                                            value_55 = value_54 >= 0.0
                                            value_56 = value_55
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_56:
                                            break
                                        try:
                                            def value_57():
                                                nonlocal local_t2p_l7130_49ca8705f0_50
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_58 = local_t2p_l7129_7b562e78c6_45.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l7130_49ca8705f0_50
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_59, value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        local_t2p_l7131_5041ce7323_62 = value_62
                                                        _roots.scopes[-1].append(local_t2p_l7131_5041ce7323_62)
                                                    with _roots.heap.statement_context:
                                                        value_64 = _Cell("code")
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(False)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_64, value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        local_t2p_l7132_a775118c67_66 = _roots.bind(_Cell(value_66))
                                                    with _roots.heap.statement_context:
                                                        value_68 = local_t2p_l7132_a775118c67_66.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_70 = local_t2p_l7131_5041ce7323_62
                                                                local_t2p_l7133_8dfd97db4b_70 = value_70
                                                                _roots.scopes[-1].append(local_t2p_l7133_8dfd97db4b_70)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_72 = local_t2p_l7133_8dfd97db4b_70
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = "charCodeAt"
                                                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_74,))
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = _Cell(value_75)
                                                                _stmt_stack[-1].append(value_76)
                                                                value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_73, value_76)
                                                                _stmt_stack[-1].append(value_77)
                                                                local_t2p_l7134_217926ea04_77 = value_77
                                                                _roots.scopes[-1].append(local_t2p_l7134_217926ea04_77)
                                                            with _roots.heap.statement_context:
                                                                value_79 = local_t2p_l7133_8dfd97db4b_70
                                                                value_80 = _Cell(value_79)
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = local_t2p_l7134_217926ea04_77
                                                                value_82 = _Cell(value_81)
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_80, value_82)
                                                                _stmt_stack[-1].append(value_83)
                                                                local_t2p_l7135_58a40f94b0_83 = value_83
                                                                _roots.scopes[-1].append(local_t2p_l7135_58a40f94b0_83)
                                                            value_85 = local_t2p_l7135_58a40f94b0_83
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = local_t2p_l7133_8dfd97db4b_70
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = local_t2p_l7134_217926ea04_77
                                                            value_90 = _Cell(value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_91 = 0.0
                                                                    value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_91,))
                                                                    value_93 = _Cell(value_92)
                                                                    value_94 = _Vector([value_93], 1)
                                                                    local_t2p_l7136_d2aa2beaf6_94 = _roots.bind(_Cell(value_94))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_96 = _roots.keep(local_t2p_l7136_d2aa2beaf6_94)
                                                                value_97 = value_96
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_86, value_88, value_90, value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = value_99
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_101)
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l7137_e72ec5f4c4_102 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_104 = local_t2p_l7137_e72ec5f4c4_102
                                                            if value_104:
                                                                with _roots.heap.statement_context:
                                                                    value_105 = local_t2p_l7132_a775118c67_66.get()
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = _Cell(value_105)
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = _Cell(value_107)
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = 0.0
                                                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_109,))
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = _Cell(value_110)
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_108, value_111)
                                                                    value_113 = value_112
                                                                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_113,))
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = _Cell(value_114)
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_115)
                                                                    if value_116:
                                                                        try:
                                                                            local_t2p_l7137_e72ec5f4c4_102 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_117 = local_t2p_l7124_9f20be127c_8.get()
                                                                                        _stmt_stack[-1].append(value_117)
                                                                                        value_118 = _Cell(value_117)
                                                                                        _stmt_stack[-1].append(value_118)
                                                                                        value_119 = _Cell("result")
                                                                                        _stmt_stack[-1].append(value_119)
                                                                                        value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_118, value_119)
                                                                                        _stmt_stack[-1].append(value_120)
                                                                                        local_t2p_l7138_8732e0b34f_120 = value_120
                                                                                        _roots.scopes[-1].append(local_t2p_l7138_8732e0b34f_120)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_122 = local_t2p_l7138_8732e0b34f_120
                                                                                            value_123 = _Cell(value_122)
                                                                                            _stmt_stack[-1].append(value_123)
                                                                                            value_124 = "�"
                                                                                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_124,))
                                                                                            _stmt_stack[-1].append(value_125)
                                                                                            value_126 = _Cell(value_125)
                                                                                            _stmt_stack[-1].append(value_126)
                                                                                            value_127 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_123, value_126)
                                                                                            _stmt_stack[-1].append(value_127)
                                                                                            local_t2p_l7139_9dede0aacb_127 = value_127
                                                                                            _roots.scopes[-1].append(local_t2p_l7139_9dede0aacb_127)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_129 = local_t2p_l7124_9f20be127c_8.get()
                                                                                            _stmt_stack[-1].append(value_129)
                                                                                            value_130 = _Cell(value_129)
                                                                                            _stmt_stack[-1].append(value_130)
                                                                                            value_131 = local_t2p_l7139_9dede0aacb_127
                                                                                            value_132 = _Cell(value_131)
                                                                                            _stmt_stack[-1].append(value_132)
                                                                                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_130, value_132)
                                                                                        value_134 = local_t2p_l7139_9dede0aacb_127
                                                                                        value_135 = value_134
                                                                                    value_136 = _roots.keep(value_135)
                                                                                value_137 = _roots.keep(value_136)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_138 = local_t2p_l7137_e72ec5f4c4_102
                                                            if value_138:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_139 = local_t2p_l7132_a775118c67_66.get()
                                                                            _stmt_stack[-1].append(value_139)
                                                                            value_140 = _Cell(value_139)
                                                                            _stmt_stack[-1].append(value_140)
                                                                            value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                                                                            _stmt_stack[-1].append(value_141)
                                                                            value_142 = _Cell(value_141)
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = 32.0
                                                                            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_143,))
                                                                            _stmt_stack[-1].append(value_144)
                                                                            value_145 = _Cell(value_144)
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = _Cell("Lt")
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsRelational_357403____dadea94a1a(state, value_142, value_145, value_146)
                                                                            value_148 = value_147
                                                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_148,))
                                                                            _stmt_stack[-1].append(value_149)
                                                                            local_t2p_l7140_3d31041614_149 = value_149
                                                                            _roots.scopes[-1].append(local_t2p_l7140_3d31041614_149)
                                                                        value_151 = local_t2p_l7140_3d31041614_149
                                                                        value_152 = _Cell(value_151)
                                                                        _stmt_stack[-1].append(value_152)
                                                                        value_153 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_152)
                                                                        if value_153:
                                                                            value_155 = local_t2p_l7140_3d31041614_149
                                                                            value_154 = value_155
                                                                        else:
                                                                            value_156 = local_t2p_l7132_a775118c67_66.get()
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = _Cell(value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = _Cell(value_158)
                                                                            _stmt_stack[-1].append(value_159)
                                                                            value_160 = 127.0
                                                                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_160,))
                                                                            _stmt_stack[-1].append(value_161)
                                                                            value_162 = _Cell(value_161)
                                                                            _stmt_stack[-1].append(value_162)
                                                                            value_163 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_159, value_162)
                                                                            value_164 = value_163
                                                                            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_164,))
                                                                            _stmt_stack[-1].append(value_165)
                                                                            value_154 = value_165
                                                                        value_166 = _roots.keep(value_154)
                                                                    value_167 = _Cell(value_166)
                                                                    _stmt_stack[-1].append(value_167)
                                                                    value_168 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_167)
                                                                    if value_168:
                                                                        try:
                                                                            local_t2p_l7137_e72ec5f4c4_102 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_169 = local_t2p_l7124_9f20be127c_8.get()
                                                                                        _stmt_stack[-1].append(value_169)
                                                                                        value_170 = _Cell(value_169)
                                                                                        _stmt_stack[-1].append(value_170)
                                                                                        value_171 = _Cell("result")
                                                                                        _stmt_stack[-1].append(value_171)
                                                                                        value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_170, value_171)
                                                                                        _stmt_stack[-1].append(value_172)
                                                                                        local_t2p_l7141_c1e15c783c_172 = value_172
                                                                                        _roots.scopes[-1].append(local_t2p_l7141_c1e15c783c_172)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_174 = local_t2p_l7141_c1e15c783c_172
                                                                                            value_175 = _Cell(value_174)
                                                                                            _stmt_stack[-1].append(value_175)
                                                                                            def value_176():
                                                                                                nonlocal local_t2p_l7130_49ca8705f0_50, local_t2p_l7137_e72ec5f4c4_102
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_177 = local_t2p_l7132_a775118c67_66.get()
                                                                                                        _stmt_stack[-1].append(value_177)
                                                                                                        value_178 = _Cell(value_177)
                                                                                                        _stmt_stack[-1].append(value_178)
                                                                                                        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                                                                                        _stmt_stack[-1].append(value_179)
                                                                                                        local_t2p_l7142_647f47d9ed_179 = value_179
                                                                                                        _roots.scopes[-1].append(local_t2p_l7142_647f47d9ed_179)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_181 = local_t2p_l7142_647f47d9ed_179
                                                                                                        value_182 = _Cell(value_181)
                                                                                                        _stmt_stack[-1].append(value_182)
                                                                                                        value_183 = "toString"
                                                                                                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_183,))
                                                                                                        _stmt_stack[-1].append(value_184)
                                                                                                        value_185 = _Cell(value_184)
                                                                                                        _stmt_stack[-1].append(value_185)
                                                                                                        value_186 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_182, value_185)
                                                                                                        _stmt_stack[-1].append(value_186)
                                                                                                        local_t2p_l7143_1adb6e9c1b_186 = value_186
                                                                                                        _roots.scopes[-1].append(local_t2p_l7143_1adb6e9c1b_186)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_188 = local_t2p_l7142_647f47d9ed_179
                                                                                                        value_189 = _Cell(value_188)
                                                                                                        _stmt_stack[-1].append(value_189)
                                                                                                        value_190 = local_t2p_l7143_1adb6e9c1b_186
                                                                                                        value_191 = _Cell(value_190)
                                                                                                        _stmt_stack[-1].append(value_191)
                                                                                                        value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_189, value_191)
                                                                                                        _stmt_stack[-1].append(value_192)
                                                                                                        local_t2p_l7144_4647cb632a_192 = value_192
                                                                                                        _roots.scopes[-1].append(local_t2p_l7144_4647cb632a_192)
                                                                                                    value_194 = local_t2p_l7144_4647cb632a_192
                                                                                                    value_195 = _Cell(value_194)
                                                                                                    _stmt_stack[-1].append(value_195)
                                                                                                    value_196 = local_t2p_l7142_647f47d9ed_179
                                                                                                    value_197 = _Cell(value_196)
                                                                                                    _stmt_stack[-1].append(value_197)
                                                                                                    value_198 = local_t2p_l7143_1adb6e9c1b_186
                                                                                                    value_199 = _Cell(value_198)
                                                                                                    _stmt_stack[-1].append(value_199)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_200 = 16.0
                                                                                                            value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_200,))
                                                                                                            value_202 = _Cell(value_201)
                                                                                                            value_203 = _Vector([value_202], 1)
                                                                                                            local_t2p_l7145_262534f77e_203 = _roots.bind(_Cell(value_203))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_205 = _roots.keep(local_t2p_l7145_262534f77e_203)
                                                                                                        value_206 = value_205
                                                                                                    value_207 = _Cell(value_206)
                                                                                                    _stmt_stack[-1].append(value_207)
                                                                                                    value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_195, value_197, value_199, value_207)
                                                                                                    _stmt_stack[-1].append(value_208)
                                                                                                    value_209 = value_208
                                                                                                return value_209
                                                                                            value_210 = _roots.keep(value_176())
                                                                                            value_211 = _Cell(value_210)
                                                                                            _stmt_stack[-1].append(value_211)
                                                                                            value_212 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_211)
                                                                                            value_213 = value_212 + " "
                                                                                            value_214 = "\\" + value_213
                                                                                            value_215 = value_214
                                                                                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_215,))
                                                                                            _stmt_stack[-1].append(value_216)
                                                                                            value_217 = _Cell(value_216)
                                                                                            _stmt_stack[-1].append(value_217)
                                                                                            value_218 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_175, value_217)
                                                                                            _stmt_stack[-1].append(value_218)
                                                                                            local_t2p_l7146_9b14933544_218 = value_218
                                                                                            _roots.scopes[-1].append(local_t2p_l7146_9b14933544_218)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_220 = local_t2p_l7124_9f20be127c_8.get()
                                                                                            _stmt_stack[-1].append(value_220)
                                                                                            value_221 = _Cell(value_220)
                                                                                            _stmt_stack[-1].append(value_221)
                                                                                            value_222 = local_t2p_l7146_9b14933544_218
                                                                                            value_223 = _Cell(value_222)
                                                                                            _stmt_stack[-1].append(value_223)
                                                                                            value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_221, value_223)
                                                                                        value_225 = local_t2p_l7146_9b14933544_218
                                                                                        value_226 = value_225
                                                                                    value_227 = _roots.keep(value_226)
                                                                                value_228 = _roots.keep(value_227)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_229 = local_t2p_l7137_e72ec5f4c4_102
                                                            if value_229:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_230 = local_t2p_l7131_5041ce7323_62
                                                                            value_231 = _Cell(value_230)
                                                                            _stmt_stack[-1].append(value_231)
                                                                            value_232 = "\""
                                                                            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_232,))
                                                                            _stmt_stack[-1].append(value_233)
                                                                            value_234 = _Cell(value_233)
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_231, value_234)
                                                                            value_236 = value_235
                                                                            value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_236,))
                                                                            _stmt_stack[-1].append(value_237)
                                                                            local_t2p_l7147_0f963edd59_237 = value_237
                                                                            _roots.scopes[-1].append(local_t2p_l7147_0f963edd59_237)
                                                                        value_239 = local_t2p_l7147_0f963edd59_237
                                                                        value_240 = _Cell(value_239)
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_240)
                                                                        if value_241:
                                                                            value_243 = local_t2p_l7147_0f963edd59_237
                                                                            value_242 = value_243
                                                                        else:
                                                                            value_244 = local_t2p_l7131_5041ce7323_62
                                                                            value_245 = _Cell(value_244)
                                                                            _stmt_stack[-1].append(value_245)
                                                                            value_246 = "\\"
                                                                            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_246,))
                                                                            _stmt_stack[-1].append(value_247)
                                                                            value_248 = _Cell(value_247)
                                                                            _stmt_stack[-1].append(value_248)
                                                                            value_249 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_245, value_248)
                                                                            value_250 = value_249
                                                                            value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_250,))
                                                                            _stmt_stack[-1].append(value_251)
                                                                            value_242 = value_251
                                                                        value_252 = _roots.keep(value_242)
                                                                    value_253 = _Cell(value_252)
                                                                    _stmt_stack[-1].append(value_253)
                                                                    value_254 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_253)
                                                                    if value_254:
                                                                        try:
                                                                            local_t2p_l7137_e72ec5f4c4_102 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_255 = local_t2p_l7124_9f20be127c_8.get()
                                                                                        _stmt_stack[-1].append(value_255)
                                                                                        value_256 = _Cell(value_255)
                                                                                        _stmt_stack[-1].append(value_256)
                                                                                        value_257 = _Cell("result")
                                                                                        _stmt_stack[-1].append(value_257)
                                                                                        value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_256, value_257)
                                                                                        _stmt_stack[-1].append(value_258)
                                                                                        local_t2p_l7148_52c2d6a4a7_258 = value_258
                                                                                        _roots.scopes[-1].append(local_t2p_l7148_52c2d6a4a7_258)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_260 = local_t2p_l7148_52c2d6a4a7_258
                                                                                            value_261 = _Cell(value_260)
                                                                                            _stmt_stack[-1].append(value_261)
                                                                                            value_262 = local_t2p_l7131_5041ce7323_62
                                                                                            value_263 = _Cell(value_262)
                                                                                            _stmt_stack[-1].append(value_263)
                                                                                            value_264 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_263)
                                                                                            value_265 = value_264 + ""
                                                                                            value_266 = "\\" + value_265
                                                                                            value_267 = value_266
                                                                                            value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_267,))
                                                                                            _stmt_stack[-1].append(value_268)
                                                                                            value_269 = _Cell(value_268)
                                                                                            _stmt_stack[-1].append(value_269)
                                                                                            value_270 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_261, value_269)
                                                                                            _stmt_stack[-1].append(value_270)
                                                                                            local_t2p_l7149_b1a7c1430e_270 = value_270
                                                                                            _roots.scopes[-1].append(local_t2p_l7149_b1a7c1430e_270)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_272 = local_t2p_l7124_9f20be127c_8.get()
                                                                                            _stmt_stack[-1].append(value_272)
                                                                                            value_273 = _Cell(value_272)
                                                                                            _stmt_stack[-1].append(value_273)
                                                                                            value_274 = local_t2p_l7149_b1a7c1430e_270
                                                                                            value_275 = _Cell(value_274)
                                                                                            _stmt_stack[-1].append(value_275)
                                                                                            value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_273, value_275)
                                                                                        value_277 = local_t2p_l7149_b1a7c1430e_270
                                                                                        value_278 = value_277
                                                                                    value_279 = _roots.keep(value_278)
                                                                                value_280 = _roots.keep(value_279)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_281 = local_t2p_l7137_e72ec5f4c4_102
                                                            if value_281:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_282 = local_t2p_l7124_9f20be127c_8.get()
                                                                                _stmt_stack[-1].append(value_282)
                                                                                value_283 = _Cell(value_282)
                                                                                _stmt_stack[-1].append(value_283)
                                                                                value_284 = _Cell("result")
                                                                                _stmt_stack[-1].append(value_284)
                                                                                value_285 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_283, value_284)
                                                                                _stmt_stack[-1].append(value_285)
                                                                                local_t2p_l7150_1b3cd048f8_285 = value_285
                                                                                _roots.scopes[-1].append(local_t2p_l7150_1b3cd048f8_285)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_287 = local_t2p_l7150_1b3cd048f8_285
                                                                                    value_288 = _Cell(value_287)
                                                                                    _stmt_stack[-1].append(value_288)
                                                                                    value_289 = local_t2p_l7131_5041ce7323_62
                                                                                    value_290 = _Cell(value_289)
                                                                                    _stmt_stack[-1].append(value_290)
                                                                                    value_291 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_288, value_290)
                                                                                    _stmt_stack[-1].append(value_291)
                                                                                    local_t2p_l7151_150b11d732_291 = value_291
                                                                                    _roots.scopes[-1].append(local_t2p_l7151_150b11d732_291)
                                                                                with _roots.heap.statement_context:
                                                                                    value_293 = local_t2p_l7124_9f20be127c_8.get()
                                                                                    _stmt_stack[-1].append(value_293)
                                                                                    value_294 = _Cell(value_293)
                                                                                    _stmt_stack[-1].append(value_294)
                                                                                    value_295 = local_t2p_l7151_150b11d732_291
                                                                                    value_296 = _Cell(value_295)
                                                                                    _stmt_stack[-1].append(value_296)
                                                                                    value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_294, value_296)
                                                                                value_298 = local_t2p_l7151_150b11d732_291
                                                                                value_299 = value_298
                                                                            value_300 = _roots.keep(value_299)
                                                                        value_301 = _roots.keep(value_300)
                                                            else:
                                                                pass
                                            value_57()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_302():
                                                nonlocal local_t2p_l7130_49ca8705f0_50
                                                _stmt_stack.append([])
                                                try:
                                                    value_303 = local_t2p_l7129_7b562e78c6_45.get()
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = local_t2p_l7130_49ca8705f0_50
                                                    value_306 = value_305 + 1.0
                                                    value_307 = _Cell(value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_304, value_307)
                                                    local_t2p_l7130_49ca8705f0_50 = value_308
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_302()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_53:
                                if value_53.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l7152_3445aa0bfa_308 = _roots.bind(_Cell(value_53.value))
                                        with _roots.heap.statement_context:
                                            value_310 = None
                                            try:
                                                try:
                                                    def value_312():
                                                        nonlocal local_t2p_l7130_49ca8705f0_50
                                                        with _roots.heap.statement_context:
                                                            value_313 = local_t2p_l7129_7b562e78c6_45.get()
                                                            _stmt_stack[-1].append(value_313)
                                                            value_314 = _Cell(value_313)
                                                            _stmt_stack[-1].append(value_314)
                                                            value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_314)
                                                    value_312()
                                                except _Thrown as value_311:
                                                    if value_311.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l7153_74c4e8ba4f_315 = _roots.bind(_Cell(value_311.value))
                                                    else:
                                                        raise
                                            except BaseException as value_311:
                                                value_310 = value_311
                                            if not isinstance(value_310, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_310):
                                                        pass
                                                except BaseException as value_311:
                                                    value_310 = value_311
                                            if value_310 is not None:
                                                raise value_310
                                        _stmt_stack.append([])
                                        try:
                                            value_317 = local_t2p_l7152_3445aa0bfa_308.get()
                                            _stmt_stack[-1].append(value_317)
                                            raise _Thrown("_exception_1aae260824799b", value_317, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_53:
                            value_52 = value_53
                        if not isinstance(value_52, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_52):
                                    _stmt_stack.append([])
                                    try:
                                        value_318 = local_t2p_l7129_7b562e78c6_45.get()
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = _Cell(value_318)
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_319)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_53:
                                value_52 = value_53
                        if value_52 is not None:
                            raise value_52
            _stmt_stack.append([])
            try:
                value_321 = local_t2p_l7124_9f20be127c_8.get()
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_324)
                value_326 = value_325 + "\""
                value_327 = "" + value_326
                value_328 = value_327
                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_328,))
                _stmt_stack[-1].append(value_329)
                raise _Return(value_329)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_330)
                raise _Return(value_330)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_78947____e59a001173 = False
def fn_resource_0_mjs_t2p_call_78947____e59a001173(state, local_t2p_l7212_6c0840b09c_0, local_t2p_l7213_8f2cddc7e7_1, local_t2p_l7214_76c3a8b6b7_2, local_t2p_l7215_ee75b24c3c_3, local_t2p_l7216_78faad439f_4):
    "Generated function: fn_resource_0_mjs_t2p_call_78947____e59a001173"
    global _linked_fn_resource_0_mjs_t2p_call_78947____e59a001173, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_78947____e59a001173:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_78947____e59a001173 = True
    with state._heap.frame(state, (local_t2p_l7212_6c0840b09c_0, local_t2p_l7213_8f2cddc7e7_1, local_t2p_l7214_76c3a8b6b7_2, local_t2p_l7215_ee75b24c3c_3, local_t2p_l7216_78faad439f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7212_6c0840b09c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7216_78faad439f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7213_8f2cddc7e7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7214_76c3a8b6b7_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7215_ee75b24c3c_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7216_78faad439f_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7216_78faad439f_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7216_78faad439f_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_78947____30f4986fce(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_84276____c356c963bb = False
def fn_resource_0_mjs_t2p_fn_84276____c356c963bb(state, local_t2p_l7227_efeec548d1_0, local_t2p_l7228_c4401d79f6_1, local_t2p_l7229_f78b47c1aa_2, local_t2p_l7230_bc9d521ebb_3, local_t2p_l7231_99f46aafd5_4, local_t2p_l7232_ba525b2220_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_84276____c356c963bb"
    global _linked_fn_resource_0_mjs_t2p_fn_84276____c356c963bb, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_ea6b3ecffbf5, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_84276____c356c963bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_84276____c356c963bb = True
    with state._heap.frame(state, (local_t2p_l7227_efeec548d1_0, local_t2p_l7228_c4401d79f6_1, local_t2p_l7229_f78b47c1aa_2, local_t2p_l7230_bc9d521ebb_3, local_t2p_l7231_99f46aafd5_4, local_t2p_l7232_ba525b2220_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("ready")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7233_7cf1dede9e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7233_7cf1dede9e_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("setReady")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l7234_7edd4e3d81_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7234_7edd4e3d81_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = 0.0
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_15,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = local_t2p_l7227_efeec548d1_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell("useState")
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = False
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_27,))
                        value_29 = _Cell(value_28)
                        value_30 = _Vector([value_29], 1)
                        local_t2p_l7235_5e4041d979_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l7235_5e4041d979_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_24, value_26, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l7236_63bb624412_39 = _roots.bind(_Cell(value_39))
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l7233_7cf1dede9e_9
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l7237_fcb86d4a55_42 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_44 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l7236_63bb624412_39.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l7237_fcb86d4a55_42.value = value_49
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_45:
                                if value_45.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l7238_f05eaaae13_49 = _roots.bind(_Cell(value_45.value))
                                        with _roots.heap.statement_context:
                                            value_51 = None
                                            try:
                                                try:
                                                    def value_53():
                                                        with _roots.heap.statement_context:
                                                            value_54 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_56 = local_t2p_l7236_63bb624412_39.get()
                                                                        _stmt_stack[-1].append(value_56)
                                                                        value_57 = _Cell(value_56)
                                                                        _stmt_stack[-1].append(value_57)
                                                                        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_57)
                                                                except _Thrown as value_55:
                                                                    if value_55.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l7239_fed4d00f90_58 = _roots.bind(_Cell(value_55.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_55:
                                                                value_54 = value_55
                                                            if not isinstance(value_54, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_54):
                                                                        pass
                                                                except BaseException as value_55:
                                                                    value_54 = value_55
                                                            if value_54 is not None:
                                                                raise value_54
                                                    value_53()
                                                except _Thrown as value_52:
                                                    if value_52.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l7240_258fbce07f_59 = _roots.bind(_Cell(value_52.value))
                                                    else:
                                                        raise
                                            except BaseException as value_52:
                                                value_51 = value_52
                                            if not isinstance(value_51, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_51):
                                                        pass
                                                except BaseException as value_52:
                                                    value_51 = value_52
                                            if value_51 is not None:
                                                raise value_51
                                        _stmt_stack.append([])
                                        try:
                                            value_61 = local_t2p_l7238_f05eaaae13_49.get()
                                            _stmt_stack[-1].append(value_61)
                                            raise _Thrown("_exception_1aae260824799b", value_61, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_45:
                            value_44 = value_45
                        if not isinstance(value_44, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_44):
                                    pass
                            except BaseException as value_45:
                                value_44 = value_45
                        if value_44 is not None:
                            raise value_44
                    value_62 = local_t2p_l7237_fcb86d4a55_42.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_64)
            with _roots.heap.statement_context:
                value_66 = local_t2p_l7234_7edd4e3d81_13
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l7241_b5addc4f08_67 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_69 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l7236_63bb624412_39.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_72, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    local_t2p_l7241_b5addc4f08_67.value = value_74
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_70:
                                if value_70.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l7242_d3d0cbcde4_74 = _roots.bind(_Cell(value_70.value))
                                        with _roots.heap.statement_context:
                                            value_76 = None
                                            try:
                                                try:
                                                    def value_78():
                                                        with _roots.heap.statement_context:
                                                            value_79 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_81 = local_t2p_l7236_63bb624412_39.get()
                                                                        _stmt_stack[-1].append(value_81)
                                                                        value_82 = _Cell(value_81)
                                                                        _stmt_stack[-1].append(value_82)
                                                                        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_82)
                                                                except _Thrown as value_80:
                                                                    if value_80.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l7243_916ff4543d_83 = _roots.bind(_Cell(value_80.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_80:
                                                                value_79 = value_80
                                                            if not isinstance(value_79, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_79):
                                                                        pass
                                                                except BaseException as value_80:
                                                                    value_79 = value_80
                                                            if value_79 is not None:
                                                                raise value_79
                                                    value_78()
                                                except _Thrown as value_77:
                                                    if value_77.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l7244_93ec0a55f9_84 = _roots.bind(_Cell(value_77.value))
                                                    else:
                                                        raise
                                            except BaseException as value_77:
                                                value_76 = value_77
                                            if not isinstance(value_76, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_76):
                                                        pass
                                                except BaseException as value_77:
                                                    value_76 = value_77
                                            if value_76 is not None:
                                                raise value_76
                                        _stmt_stack.append([])
                                        try:
                                            value_86 = local_t2p_l7242_d3d0cbcde4_74.get()
                                            _stmt_stack[-1].append(value_86)
                                            raise _Thrown("_exception_1aae260824799b", value_86, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_70:
                            value_69 = value_70
                        if not isinstance(value_69, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_69):
                                    pass
                            except BaseException as value_70:
                                value_69 = value_70
                        if value_69 is not None:
                            raise value_69
                    value_87 = local_t2p_l7241_b5addc4f08_67.get()
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_89)
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l7236_63bb624412_39.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(2.0)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_92, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_95 = 0.0
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_95,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = local_t2p_l7227_efeec548d1_0.get()
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = _Cell("useLayoutEffect")
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_100, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_107 = _Cell("")
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(0.0)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("()=>{setReady(true)}")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(True)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l7234_7edd4e3d81_13
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        def value_114(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_84378____9dff6ac9b5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_115 = capture0.get()
                                value_116 = _Cell(value_115)
                                return value_114(value_116)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_84378____9dff6ac9b5, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_84378____9dff6ac9b5), (state, capture0,))
                        value_117 = _roots.keep(value_114(value_113))
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_107, value_108, value_109, value_110, value_111, value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = _Vector([], 0)
                                local_t2p_l7245_7a959b7409_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l7245_7a959b7409_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _roots.keep(_Vector([value_120, value_127], 2))
                        local_t2p_l7246_51bf5d24ae_128 = _roots.bind(_Cell(value_128))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = _roots.keep(local_t2p_l7246_51bf5d24ae_128)
                    value_131 = value_130
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("")
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(False)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_104, value_106, value_132, value_133, value_134)
                _stmt_stack[-1].append(value_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_136 = local_t2p_l7233_7cf1dede9e_9
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_139)
                if value_140:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_141 = local_t2p_l7232_ba525b2220_5.get()
                                local_t2p_l7247_80ada56a8c_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l7247_80ada56a8c_141)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l7247_80ada56a8c_141
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = "app"
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_145,))
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_144, value_147)
                                _stmt_stack[-1].append(value_148)
                                local_t2p_l7248_0654b6ec94_148 = value_148
                                _roots.scopes[-1].append(local_t2p_l7248_0654b6ec94_148)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l7247_80ada56a8c_141
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = local_t2p_l7248_0654b6ec94_148
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_151, value_153)
                                _stmt_stack[-1].append(value_154)
                                local_t2p_l7249_dd361b0902_154 = value_154
                                _roots.scopes[-1].append(local_t2p_l7249_dd361b0902_154)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_156 = local_t2p_l7249_dd361b0902_154
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = local_t2p_l7247_80ada56a8c_141
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = local_t2p_l7248_0654b6ec94_148
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            with _roots.heap.scope_context:
                                try:
                                    value_162 = _Vector([], 0)
                                    local_t2p_l7250_5e32d59d6a_162 = _roots.bind(_Cell(value_162))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_164 = _roots.keep(local_t2p_l7250_5e32d59d6a_162)
                                value_165 = value_164
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_157, value_159, value_161, value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = value_167
                        raise _Return(value_168)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_169 = 0.0
                        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_169,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_171 = local_t2p_l7227_efeec548d1_0.get()
                    _stmt_stack[-1].append(value_171)
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = _Cell("createElement")
                    _stmt_stack[-1].append(value_175)
                    value_176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_174, value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = value_176
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_181 = "div"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_181,))
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_184 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_184)
                                local_t2p_l7251_46f243a554_184 = value_184
                                _roots.scopes[-1].append(local_t2p_l7251_46f243a554_184)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_186 = local_t2p_l7251_46f243a554_184
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell("className")
                                _stmt_stack[-1].append(value_188)
                                value_189 = local_t2p_l7232_ba525b2220_5.get()
                                _stmt_stack[-1].append(value_189)
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell("boot")
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_190, value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell("className")
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_193, value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_187, value_188, value_196)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l7251_46f243a554_184
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell("data-dsh-boot")
                                _stmt_stack[-1].append(value_200)
                                value_201 = ""
                                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_201,))
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_199, value_200, value_203)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_205 = local_t2p_l7251_46f243a554_184
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = _Cell("dangerouslySetInnerHTML")
                                _stmt_stack[-1].append(value_207)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                        _stmt_stack[-1].append(value_208)
                                        local_t2p_l7252_063b238aa4_208 = value_208
                                        _roots.scopes[-1].append(local_t2p_l7252_063b238aa4_208)
                                    with _roots.heap.statement_context:
                                        value_210 = local_t2p_l7252_063b238aa4_208
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell("__html")
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = local_t2p_l7232_ba525b2220_5.get()
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = _Cell(value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = _Cell("boot")
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_214, value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _Cell("html")
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_217, value_218)
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_211, value_212, value_220)
                                    value_222 = local_t2p_l7252_063b238aa4_208
                                    value_223 = value_222
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_206, value_207, value_224)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_226 = local_t2p_l7251_46f243a554_184
                            value_227 = value_226
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _roots.keep(_Vector([value_183, value_228], 2))
                        local_t2p_l7253_8e8901ebb7_229 = _roots.bind(_Cell(value_229))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_231 = _roots.keep(local_t2p_l7253_8e8901ebb7_229)
                    value_232 = value_231
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell("")
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(False)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_178, value_180, value_233, value_234, value_235)
                _stmt_stack[-1].append(value_236)
                raise _Return(value_236)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_237)
                raise _Return(value_237)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_84569____88f0d71f27 = False
def fn_resource_0_mjs_t2p_fn_84569____88f0d71f27(state, local_t2p_l7302_0e9ff3769c_0, local_t2p_l7303_74f98c17ce_1, local_t2p_l7304_a0af73dd80_2, local_t2p_l7305_4e34bc9974_3, local_t2p_l7306_9980376a8d_4, local_t2p_l7307_71721f9ba3_5, local_t2p_l7308_4eec0c69f5_6, local_t2p_l7309_f4b5666c0a_7, local_t2p_l7310_80526497f5_8, local_t2p_l7311_b2c85c1bc9_9, local_t2p_l7312_970844076a_10):
    "Generated function: fn_resource_0_mjs_t2p_fn_84569____88f0d71f27"
    global _linked_fn_resource_0_mjs_t2p_fn_84569____88f0d71f27, unit_36522bb3f655, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_84569____88f0d71f27:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_84569____88f0d71f27 = True
    with state._heap.frame(state, (local_t2p_l7302_0e9ff3769c_0, local_t2p_l7303_74f98c17ce_1, local_t2p_l7304_a0af73dd80_2, local_t2p_l7305_4e34bc9974_3, local_t2p_l7306_9980376a8d_4, local_t2p_l7307_71721f9ba3_5, local_t2p_l7308_4eec0c69f5_6, local_t2p_l7309_f4b5666c0a_7, local_t2p_l7310_80526497f5_8, local_t2p_l7311_b2c85c1bc9_9, local_t2p_l7312_970844076a_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("boot")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l7313_b8cc8e6036_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("root")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l7314_b87d432871_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7313_b8cc8e6036_14.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l7310_80526497f5_8.get()
                        local_t2p_l7315_ad8ff65107_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l7315_ad8ff65107_22)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l7315_ad8ff65107_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "querySelector"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l7316_64e89bc838_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l7316_64e89bc838_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l7315_ad8ff65107_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l7316_64e89bc838_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l7317_2cfd6e263d_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l7317_2cfd6e263d_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l7317_2cfd6e263d_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l7315_ad8ff65107_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l7316_64e89bc838_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        try:
                            value_43 = ":scope > [data-dsh-boot]"
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                            value_45 = _Cell(value_44)
                            value_46 = _Vector([value_45], 1)
                            local_t2p_l7318_7ffcfcc577_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l7318_7ffcfcc577_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_38, value_40, value_42, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_53)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l7313_b8cc8e6036_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_58, value_60)
                value_62 = not (value_61)
                value_63 = value_62
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_65)
                if value_66:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_67 = 0.0
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_67,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l7304_a0af73dd80_2.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("hydrateRoot")
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_72, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = value_74
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_79 = local_t2p_l7310_80526497f5_8.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                with _roots.heap.scope_context:
                                    try:
                                        value_81 = 0.0
                                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_81,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_83 = local_t2p_l7302_0e9ff3769c_0.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("createElement")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = value_88
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_93 = local_t2p_l7305_4e34bc9974_3.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        def value_97():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                    _stmt_stack[-1].append(value_98)
                                                    local_t2p_l7319_5a6fdb44f0_98 = value_98
                                                    _roots.scopes[-1].append(local_t2p_l7319_5a6fdb44f0_98)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_100 = local_t2p_l7319_5a6fdb44f0_98
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = _Cell("app")
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = local_t2p_l7311_b2c85c1bc9_9.get()
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_101, value_102, value_104)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_106 = local_t2p_l7319_5a6fdb44f0_98
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell("boot")
                                                    _stmt_stack[-1].append(value_108)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                            _stmt_stack[-1].append(value_109)
                                                            local_t2p_l7320_0839b8923b_109 = value_109
                                                            _roots.scopes[-1].append(local_t2p_l7320_0839b8923b_109)
                                                        with _roots.heap.statement_context:
                                                            value_111 = local_t2p_l7320_0839b8923b_109
                                                            value_112 = _Cell(value_111)
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = _Cell("className")
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = local_t2p_l7313_b8cc8e6036_14.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = _Cell(value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = _Cell(value_116)
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = _Cell("className")
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_117, value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = _Cell(value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            value_121 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_112, value_113, value_120)
                                                        with _roots.heap.statement_context:
                                                            value_122 = local_t2p_l7320_0839b8923b_109
                                                            value_123 = _Cell(value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = _Cell("html")
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = local_t2p_l7313_b8cc8e6036_14.get()
                                                            _stmt_stack[-1].append(value_125)
                                                            value_126 = _Cell(value_125)
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                                            _stmt_stack[-1].append(value_127)
                                                            value_128 = _Cell(value_127)
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = _Cell("innerHTML")
                                                            _stmt_stack[-1].append(value_129)
                                                            value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_128, value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = _Cell(value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_123, value_124, value_131)
                                                        value_133 = local_t2p_l7320_0839b8923b_109
                                                        value_134 = value_133
                                                    value_135 = _Cell(value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_107, value_108, value_135)
                                                value_137 = local_t2p_l7319_5a6fdb44f0_98
                                                value_138 = value_137
                                            return value_138
                                        value_139 = _roots.keep(value_97())
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _roots.keep(_Vector([value_96, value_140], 2))
                                        local_t2p_l7321_01064952c8_141 = _roots.bind(_Cell(value_141))
                                    value_143 = _roots.keep(local_t2p_l7321_01064952c8_141)
                                    value_144 = value_143
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell("")
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(False)
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_90, value_92, value_145, value_146, value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = local_t2p_l7312_970844076a_10.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell("options")
                                _stmt_stack[-1].append(value_152)
                                value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_151, value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _roots.keep(_Vector([value_80, value_149, value_154], 3))
                                local_t2p_l7322_2902c7e7d9_155 = _roots.bind(_Cell(value_155))
                            value_157 = _roots.keep(local_t2p_l7322_2902c7e7d9_155)
                            value_158 = value_157
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell("")
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(False)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_76, value_78, value_159, value_160, value_161)
                        _stmt_stack[-1].append(value_162)
                        raise _Return(value_162)
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_163 = local_t2p_l7314_b87d432871_18.get()
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                with _roots.heap.scope_context:
                    try:
                        value_165 = 0.0
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_165,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_167 = local_t2p_l7304_a0af73dd80_2.get()
                    _stmt_stack[-1].append(value_167)
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = _Cell("createRoot")
                    _stmt_stack[-1].append(value_171)
                    value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_170, value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = value_172
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_177 = local_t2p_l7310_80526497f5_8.get()
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = local_t2p_l7312_970844076a_10.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell("options")
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_180, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _roots.keep(_Vector([value_178, value_183], 2))
                        local_t2p_l7323_e1fda51d66_184 = _roots.bind(_Cell(value_184))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_186 = _roots.keep(local_t2p_l7323_e1fda51d66_184)
                    value_187 = value_186
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("")
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(False)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_174, value_176, value_188, value_189, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_164, value_192)
            except (_Return, _Thrown) as _stmt_error:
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
                value_194 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_196 = local_t2p_l7312_970844076a_10.get()
                                    local_t2p_l7324_7b59239125_196 = value_196
                                    _roots.scopes[-1].append(local_t2p_l7324_7b59239125_196)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_198 = local_t2p_l7324_7b59239125_196
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = "run"
                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_200,))
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_199, value_202)
                                    _stmt_stack[-1].append(value_203)
                                    local_t2p_l7325_b72902eae5_203 = value_203
                                    _roots.scopes[-1].append(local_t2p_l7325_b72902eae5_203)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_205 = local_t2p_l7324_7b59239125_196
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = local_t2p_l7325_b72902eae5_203
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_206, value_208)
                                    _stmt_stack[-1].append(value_209)
                                    local_t2p_l7326_193e2177ee_209 = value_209
                                    _roots.scopes[-1].append(local_t2p_l7326_193e2177ee_209)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_211 = local_t2p_l7326_193e2177ee_209
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l7324_7b59239125_196
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = local_t2p_l7325_b72902eae5_203
                                value_216 = _Cell(value_215)
                                _stmt_stack[-1].append(value_216)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_217 = _Cell("")
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = _Cell("()=>{(0,react_dom.flushSync)(()=>{root.render(app())})}")
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(False)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = _Cell(True)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = local_t2p_l7303_74f98c17ce_1.get()
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = local_t2p_l7311_b2c85c1bc9_9.get()
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = _Cell(value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = local_t2p_l7314_b87d432871_18.get()
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = _Cell(value_226)
                                        _stmt_stack[-1].append(value_227)
                                        def value_228(capture0, capture1, capture2):
                                            def invoke(argument3, argument4, argument5, argument6):
                                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_84931____beb506230f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                            def clone():
                                                value_229 = capture0.get()
                                                value_230 = _Cell(value_229)
                                                value_231 = capture1.get()
                                                value_232 = _storage._copy_1aae260824799b(value_231, True)
                                                value_233 = _Cell(value_232)
                                                value_234 = capture2.get()
                                                value_235 = _Cell(value_234)
                                                return value_228(value_230, value_233, value_235)
                                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_84931____beb506230f, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_84931____beb506230f), (state, capture0, capture1, capture2,))
                                        value_236 = _roots.keep(value_228(value_223, value_225, value_227))
                                        value_237 = _Cell(value_236)
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_217, value_218, value_219, value_220, value_221, value_237)
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = _Cell(value_238)
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _roots.keep(_Vector([value_239], 1))
                                        local_t2p_l7327_f32d59b4aa_240 = _roots.bind(_Cell(value_240))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_242 = _roots.keep(local_t2p_l7327_f32d59b4aa_240)
                                    value_243 = value_242
                                value_244 = _Cell(value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_212, value_214, value_216, value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = value_245
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_247 = local_t2p_l7314_b87d432871_18.get()
                            _stmt_stack[-1].append(value_247)
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                            _stmt_stack[-1].append(value_249)
                            raise _Return(value_249)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_195:
                        if value_195.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l7328_29e5eebdc1_249 = _roots.bind(_Cell(value_195.value))
                                with _roots.heap.statement_context:
                                    value_251 = None
                                    try:
                                        try:
                                            def value_253():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_254 = local_t2p_l7312_970844076a_10.get()
                                                            local_t2p_l7329_96ccbf86b0_254 = value_254
                                                            _roots.scopes[-1].append(local_t2p_l7329_96ccbf86b0_254)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_256 = local_t2p_l7329_96ccbf86b0_254
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = "run"
                                                            value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_258,))
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = _Cell(value_259)
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_257, value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            local_t2p_l7330_906394dd72_261 = value_261
                                                            _roots.scopes[-1].append(local_t2p_l7330_906394dd72_261)
                                                        with _roots.heap.statement_context:
                                                            value_263 = local_t2p_l7329_96ccbf86b0_254
                                                            value_264 = _Cell(value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            value_265 = local_t2p_l7330_906394dd72_261
                                                            value_266 = _Cell(value_265)
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_264, value_266)
                                                            _stmt_stack[-1].append(value_267)
                                                            local_t2p_l7331_ac96d48ce6_267 = value_267
                                                            _roots.scopes[-1].append(local_t2p_l7331_ac96d48ce6_267)
                                                        value_269 = local_t2p_l7331_ac96d48ce6_267
                                                        value_270 = _Cell(value_269)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = local_t2p_l7329_96ccbf86b0_254
                                                        value_272 = _Cell(value_271)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = local_t2p_l7330_906394dd72_261
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_275 = _Cell("")
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_276)
                                                                value_277 = _Cell("()=>{root.unmount()}")
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = _Cell(False)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = _Cell(True)
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = local_t2p_l7314_b87d432871_18.get()
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = _Cell(value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                def value_282(capture0):
                                                                    def invoke(argument1, argument2, argument3, argument4):
                                                                        return unit_a75de213592d.fn_resource_0_mjs_t2p_call_85028____369db7a380(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                    def clone():
                                                                        value_283 = capture0.get()
                                                                        value_284 = _Cell(value_283)
                                                                        return value_282(value_284)
                                                                    return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_85028____369db7a380, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_85028____369db7a380), (state, capture0,))
                                                                value_285 = _roots.keep(value_282(value_281))
                                                                value_286 = _Cell(value_285)
                                                                _stmt_stack[-1].append(value_286)
                                                                value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_275, value_276, value_277, value_278, value_279, value_286)
                                                                _stmt_stack[-1].append(value_287)
                                                                value_288 = _Cell(value_287)
                                                                _stmt_stack[-1].append(value_288)
                                                                value_289 = _roots.keep(_Vector([value_288], 1))
                                                                local_t2p_l7332_4828d543f9_289 = _roots.bind(_Cell(value_289))
                                                            value_291 = _roots.keep(local_t2p_l7332_4828d543f9_289)
                                                            value_292 = value_291
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_270, value_272, value_274, value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = value_294
                                            value_253()
                                        except _Thrown as value_252:
                                            if value_252.type_key == "_exception_1aae260824799b":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l7333_0db96fa6b5_295 = _roots.bind(_Cell(value_252.value))
                                                    with _roots.heap.statement_context:
                                                        value_297 = _Cell("AggregateError")
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(True)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_297, value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        def value_301():
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_302 = local_t2p_l7328_29e5eebdc1_249.get()
                                                                            value_303 = _Cell(value_302)
                                                                            value_304 = local_t2p_l7333_0db96fa6b5_295.get()
                                                                            value_305 = _Cell(value_304)
                                                                            value_306 = _Vector([value_303, value_305], 2)
                                                                            local_t2p_l7334_4071214048_306 = _roots.bind(_Cell(value_306))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_308 = _roots.keep(local_t2p_l7334_4071214048_306)
                                                                        value_309 = value_308
                                                                    value_310 = _Cell(value_309)
                                                                    _stmt_stack[-1].append(value_310)
                                                                    value_311 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_310)
                                                                    _stmt_stack[-1].append(value_311)
                                                                    value_312 = _Cell(value_311)
                                                                    _stmt_stack[-1].append(value_312)
                                                                    value_313 = "renderer: render and root cleanup failed"
                                                                    value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_313,))
                                                                    _stmt_stack[-1].append(value_314)
                                                                    value_315 = _Cell(value_314)
                                                                    _stmt_stack[-1].append(value_315)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_316 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                            _stmt_stack[-1].append(value_316)
                                                                            local_t2p_l7335_a1a8c9b88a_316 = value_316
                                                                            _roots.scopes[-1].append(local_t2p_l7335_a1a8c9b88a_316)
                                                                        with _roots.heap.statement_context:
                                                                            value_318 = local_t2p_l7335_a1a8c9b88a_316
                                                                            value_319 = _Cell(value_318)
                                                                            _stmt_stack[-1].append(value_319)
                                                                            value_320 = _Cell("cause")
                                                                            _stmt_stack[-1].append(value_320)
                                                                            value_321 = local_t2p_l7328_29e5eebdc1_249.get()
                                                                            _stmt_stack[-1].append(value_321)
                                                                            value_322 = _Cell(value_321)
                                                                            _stmt_stack[-1].append(value_322)
                                                                            value_323 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_319, value_320, value_322)
                                                                        value_324 = local_t2p_l7335_a1a8c9b88a_316
                                                                        value_325 = value_324
                                                                    value_326 = _Cell(value_325)
                                                                    _stmt_stack[-1].append(value_326)
                                                                    value_327 = _roots.keep(_Vector([value_312, value_315, value_326], 3))
                                                                    local_t2p_l7336_7d66dac51f_327 = _roots.bind(_Cell(value_327))
                                                                value_329 = _roots.keep(local_t2p_l7336_7d66dac51f_327)
                                                                value_330 = value_329
                                                            return value_330
                                                        value_331 = _roots.keep(value_301())
                                                        value_332 = _Cell(value_331)
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_300, value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        raise _Thrown("_exception_1aae260824799b", value_333, True)
                                            else:
                                                raise
                                    except BaseException as value_252:
                                        value_251 = value_252
                                    if not isinstance(value_251, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_251):
                                                pass
                                        except BaseException as value_252:
                                            value_251 = value_252
                                    if value_251 is not None:
                                        raise value_251
                                _stmt_stack.append([])
                                try:
                                    value_334 = local_t2p_l7328_29e5eebdc1_249.get()
                                    _stmt_stack[-1].append(value_334)
                                    raise _Thrown("_exception_1aae260824799b", value_334, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_195:
                    value_194 = value_195
                if not isinstance(value_194, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_194):
                            pass
                    except BaseException as value_195:
                        value_194 = value_195
                if value_194 is not None:
                    raise value_194
            _stmt_stack.append([])
            try:
                value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_335)
                raise _Return(value_335)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_86976____c5af51554f = False
def fn_resource_0_mjs_t2p_fn_86976____c5af51554f(state, local_t2p_l7374_60ae8455b3_0, local_t2p_l7375_875fff59c1_1, local_t2p_l7376_b7dd55d66e_2, local_t2p_l7377_d580c5f938_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_86976____c5af51554f"
    global _linked_fn_resource_0_mjs_t2p_fn_86976____c5af51554f, unit_2a4ff9200202, unit_978244ecfe9e
    if not _linked_fn_resource_0_mjs_t2p_fn_86976____c5af51554f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_resource_0_mjs_t2p_fn_86976____c5af51554f = True
    with state._heap.frame(state, (local_t2p_l7374_60ae8455b3_0, local_t2p_l7375_875fff59c1_1, local_t2p_l7376_b7dd55d66e_2, local_t2p_l7377_d580c5f938_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("()=>{renderer.dispose()}")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7374_60ae8455b3_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_86980____1d697d5022(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_86980____1d697d5022, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_86980____1d697d5022), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_5, value_6, value_7, value_8, value_9, value_16)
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

_linked_fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc = False
def fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc(state, local_t2p_l7393_555b81b06b_0, local_t2p_l7394_cdda8a92a5_1, local_t2p_l7395_7d4d3f795b_2, local_t2p_l7396_ed91c41278_3, local_t2p_l7397_6c708e6d0b_4):
    "Generated function: fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc"
    global _linked_fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc, unit_508c2b477129, unit_9c1b629d12e9
    if not _linked_fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        _linked_fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc = True
    with state._heap.frame(state, (local_t2p_l7393_555b81b06b_0, local_t2p_l7394_cdda8a92a5_1, local_t2p_l7395_7d4d3f795b_2, local_t2p_l7396_ed91c41278_3, local_t2p_l7397_6c708e6d0b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7395_7d4d3f795b_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7396_ed91c41278_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7397_6c708e6d0b_4.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7393_555b81b06b_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7394_cdda8a92a5_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_508c2b477129.fn_resource_0_mjs_t2p_generator_86947_86958_c7f392e54d(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_1aae260824799b(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        return value_16(value_19, value_21)
                    return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_generator_86947_86958_c7f392e54d, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_generator_86947_86958_c7f392e54d), (state, capture0, capture1,))
                value_22 = _roots.keep(value_16(value_13, value_15))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, value_7, value_9, value_11, value_23)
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

_linked_fn_resource_0_mjs_t2p_fn_22322____3140c564d1 = False
def fn_resource_0_mjs_t2p_fn_22322____3140c564d1(state, local_t2p_l7493_180d1b6a12_0, local_t2p_l7494_f48ad28920_1, local_t2p_l7495_2d503f860f_2, local_t2p_l7496_26b784bb69_3, local_t2p_l7497_e73b5b66c7_4, local_t2p_l7498_bb060386c6_5, local_t2p_l7499_90ac5ddc4b_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_22322____3140c564d1"
    global _linked_fn_resource_0_mjs_t2p_fn_22322____3140c564d1, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_22322____3140c564d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_22322____3140c564d1 = True
    with state._heap.frame(state, (local_t2p_l7493_180d1b6a12_0, local_t2p_l7494_f48ad28920_1, local_t2p_l7495_2d503f860f_2, local_t2p_l7496_26b784bb69_3, local_t2p_l7497_e73b5b66c7_4, local_t2p_l7498_bb060386c6_5, local_t2p_l7499_90ac5ddc4b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l7495_2d503f860f_2.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l7493_180d1b6a12_0.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _roots.keep(_Vector([value_17], 1))
                                local_t2p_l7500_31a52f369e_18 = _roots.bind(_Cell(value_18))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l7500_31a52f369e_18)
                            value_21 = value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("checkIfSnapshotChanged")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(True)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_11, value_13, value_22, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l7501_8d6e1c5208_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l7501_8d6e1c5208_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l7501_8d6e1c5208_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_28)
                    if value_29:
                        value_31 = local_t2p_l7494_f48ad28920_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                        _stmt_stack[-1].append(value_37)
                                        local_t2p_l7502_56d5feb200_37 = value_37
                                        _roots.scopes[-1].append(local_t2p_l7502_56d5feb200_37)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_39 = local_t2p_l7502_56d5feb200_37
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell("inst")
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l7493_180d1b6a12_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_40, value_41, value_45)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_47 = local_t2p_l7502_56d5feb200_37
                                    value_48 = value_47
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _roots.keep(_Vector([value_49], 1))
                                local_t2p_l7503_64827ea7bb_50 = _roots.bind(_Cell(value_50))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = _roots.keep(local_t2p_l7503_64827ea7bb_50)
                            value_53 = value_52
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("forceUpdate")
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(True)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_34, value_36, value_54, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_30 = value_57
                    else:
                        value_58 = local_t2p_l7501_8d6e1c5208_25
                        value_30 = value_58
                    value_59 = _roots.keep(value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_60)
                return value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_24002____2cfd0e2429 = False
def fn_resource_0_mjs_t2p_call_24002____2cfd0e2429(state, local_t2p_l7678_c427a6daae_0, local_t2p_l7679_b6c315697e_1, local_t2p_l7680_88f2121bbf_2, local_t2p_l7681_c4a3eccf5a_3, local_t2p_l7682_ba29a7c7fb_4, local_t2p_l7683_aab61db4fa_5, local_t2p_l7684_99c0037dae_6, local_t2p_l7685_a9cf196b34_7, local_t2p_l7686_981de034eb_8, local_t2p_l7687_d38a081bba_9, local_t2p_l7688_4895c1d44d_10):
    "Generated function: fn_resource_0_mjs_t2p_call_24002____2cfd0e2429"
    global _linked_fn_resource_0_mjs_t2p_call_24002____2cfd0e2429, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_24002____2cfd0e2429:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_24002____2cfd0e2429 = True
    with state._heap.frame(state, (local_t2p_l7678_c427a6daae_0, local_t2p_l7679_b6c315697e_1, local_t2p_l7680_88f2121bbf_2, local_t2p_l7681_c4a3eccf5a_3, local_t2p_l7682_ba29a7c7fb_4, local_t2p_l7683_aab61db4fa_5, local_t2p_l7684_99c0037dae_6, local_t2p_l7685_a9cf196b34_7, local_t2p_l7686_981de034eb_8, local_t2p_l7687_d38a081bba_9, local_t2p_l7688_4895c1d44d_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l7678_c427a6daae_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7679_b6c315697e_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7680_88f2121bbf_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7681_c4a3eccf5a_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l7682_ba29a7c7fb_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7683_aab61db4fa_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l7684_99c0037dae_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7688_4895c1d44d_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7685_a9cf196b34_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l7686_981de034eb_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l7687_d38a081bba_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l7688_4895c1d44d_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_24002____47d4956582(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_25189____b443ee8a81 = False
def fn_resource_0_mjs_t2p_fn_25189____b443ee8a81(state, local_t2p_l7828_c7ca7c0d28_0, local_t2p_l7829_525be58a2b_1, local_t2p_l7830_08691f4281_2, local_t2p_l7831_d7450b21ef_3, local_t2p_l7832_2a4f7c3186_4, local_t2p_l7833_984c29c5a7_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_25189____b443ee8a81"
    global _linked_fn_resource_0_mjs_t2p_fn_25189____b443ee8a81, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_25189____b443ee8a81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_25189____b443ee8a81 = True
    with state._heap.frame(state, (local_t2p_l7828_c7ca7c0d28_0, local_t2p_l7829_525be58a2b_1, local_t2p_l7830_08691f4281_2, local_t2p_l7831_d7450b21ef_3, local_t2p_l7832_2a4f7c3186_4, local_t2p_l7833_984c29c5a7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l7833_984c29c5a7_5.get()
                        local_t2p_l7834_965b76ae31_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l7834_965b76ae31_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "exports"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        local_t2p_l7835_bf0c741edb_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l7835_bf0c741edb_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l7828_c7ca7c0d28_0.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = _Vector([], 0)
                                    local_t2p_l7836_437788b48a_18 = _roots.bind(_Cell(value_18))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_20 = _roots.keep(local_t2p_l7836_437788b48a_18)
                                value_21 = value_20
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("require_with_selector_production")
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_15, value_17, value_22, value_23, value_24)
                            _stmt_stack[-1].append(value_25)
                            local_t2p_l7837_db8266f7d8_25 = value_25
                            _roots.scopes[-1].append(local_t2p_l7837_db8266f7d8_25)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l7834_965b76ae31_7
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l7835_bf0c741edb_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l7837_db8266f7d8_25
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_28, value_30, value_32, value_33)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = local_t2p_l7837_db8266f7d8_25
                        value_36 = value_35
                    value_37 = _roots.keep(value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_37736____261047d755 = False
def fn_resource_0_mjs_t2p_call_37736____261047d755(state, local_t2p_l8089_003a3fe9a7_0, local_t2p_l8090_4fbfaffebe_1, local_t2p_l8091_2042a139ea_2, local_t2p_l8092_b41a597ed0_3, local_t2p_l8093_ca107e7dd0_4, local_t2p_l8094_10949e45de_5, local_t2p_l8095_94cb069e31_6, local_t2p_l8096_45cc366f12_7):
    "Generated function: fn_resource_0_mjs_t2p_call_37736____261047d755"
    global _linked_fn_resource_0_mjs_t2p_call_37736____261047d755, unit_0f7ae018257e
    if not _linked_fn_resource_0_mjs_t2p_call_37736____261047d755:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        _linked_fn_resource_0_mjs_t2p_call_37736____261047d755 = True
    with state._heap.frame(state, (local_t2p_l8089_003a3fe9a7_0, local_t2p_l8090_4fbfaffebe_1, local_t2p_l8091_2042a139ea_2, local_t2p_l8092_b41a597ed0_3, local_t2p_l8093_ca107e7dd0_4, local_t2p_l8094_10949e45de_5, local_t2p_l8095_94cb069e31_6, local_t2p_l8096_45cc366f12_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8089_003a3fe9a7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8090_4fbfaffebe_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8091_2042a139ea_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8092_b41a597ed0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l8093_ca107e7dd0_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l8095_94cb069e31_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8094_10949e45de_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_method_37736____bf3a5dd603(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_resource_0_mjs_t2p_call_38060____737ee9c859 = False
def fn_resource_0_mjs_t2p_call_38060____737ee9c859(state, local_t2p_l8132_135451a2d7_0, local_t2p_l8133_16df63ad27_1, local_t2p_l8134_f64d5ef133_2, local_t2p_l8135_dc4d42cd31_3, local_t2p_l8136_4ce396432e_4, local_t2p_l8137_d119f785cd_5, local_t2p_l8138_b3b4548175_6):
    "Generated function: fn_resource_0_mjs_t2p_call_38060____737ee9c859"
    global _linked_fn_resource_0_mjs_t2p_call_38060____737ee9c859, unit_05b0e11c6767, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_38060____737ee9c859:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_38060____737ee9c859 = True
    with state._heap.frame(state, (local_t2p_l8132_135451a2d7_0, local_t2p_l8133_16df63ad27_1, local_t2p_l8134_f64d5ef133_2, local_t2p_l8135_dc4d42cd31_3, local_t2p_l8136_4ce396432e_4, local_t2p_l8137_d119f785cd_5, local_t2p_l8138_b3b4548175_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8132_135451a2d7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8133_16df63ad27_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8134_f64d5ef133_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8135_dc4d42cd31_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8137_d119f785cd_5.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8136_4ce396432e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8138_b3b4548175_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_method_38060____170c04d5d1(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_resource_0_mjs_t2p_call_38162____a4c3cc4ccd = False
def fn_resource_0_mjs_t2p_call_38162____a4c3cc4ccd(state, local_t2p_l8154_239e9d8a2b_0, local_t2p_l8155_fd43152087_1, local_t2p_l8156_4b41808f8c_2, local_t2p_l8157_aec20828a7_3, local_t2p_l8158_b75b7c2a9c_4, local_t2p_l8159_4c9e37d2da_5, local_t2p_l8160_fe6da1646d_6):
    "Generated function: fn_resource_0_mjs_t2p_call_38162____a4c3cc4ccd"
    global _linked_fn_resource_0_mjs_t2p_call_38162____a4c3cc4ccd, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_38162____a4c3cc4ccd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_38162____a4c3cc4ccd = True
    with state._heap.frame(state, (local_t2p_l8154_239e9d8a2b_0, local_t2p_l8155_fd43152087_1, local_t2p_l8156_4b41808f8c_2, local_t2p_l8157_aec20828a7_3, local_t2p_l8158_b75b7c2a9c_4, local_t2p_l8159_4c9e37d2da_5, local_t2p_l8160_fe6da1646d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8154_239e9d8a2b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8155_fd43152087_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8156_4b41808f8c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8157_aec20828a7_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8159_4c9e37d2da_5.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8158_b75b7c2a9c_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8160_fe6da1646d_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_method_38162____a85b0beb5e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3 = False
def fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3(state, local_t2p_l8340_bbf218c1f8_0, local_t2p_l8341_766dbf9c23_1, local_t2p_l8342_b162f4751e_2, local_t2p_l8343_c29f5a2bfd_3, local_t2p_l8344_1bd2b91c6a_4, local_t2p_l8345_33a0397cb8_5):
    "Generated function: fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3"
    global _linked_fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3, unit_891d62c5f64a
    if not _linked_fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        _linked_fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3 = True
    with state._heap.frame(state, (local_t2p_l8340_bbf218c1f8_0, local_t2p_l8341_766dbf9c23_1, local_t2p_l8342_b162f4751e_2, local_t2p_l8343_c29f5a2bfd_3, local_t2p_l8344_1bd2b91c6a_4, local_t2p_l8345_33a0397cb8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8340_bbf218c1f8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8341_766dbf9c23_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8345_33a0397cb8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8342_b162f4751e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8343_c29f5a2bfd_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_66149____74b6fd6850(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_66591____6d34c5767f = False
def fn_resource_0_mjs_t2p_call_66591____6d34c5767f(state, local_t2p_l8554_dd6d9089eb_0, local_t2p_l8555_9d5322d3ae_1, local_t2p_l8556_adf33a457f_2, local_t2p_l8557_af953ecad7_3, local_t2p_l8558_f8c64aa524_4, local_t2p_l8559_78b26d2e27_5, local_t2p_l8560_9c0e0261b8_6, local_t2p_l8561_2c643cedb0_7, local_t2p_l8562_3f5d0bc098_8, local_t2p_l8563_6b0636e79c_9, local_t2p_l8564_768d94ad2c_10):
    "Generated function: fn_resource_0_mjs_t2p_call_66591____6d34c5767f"
    global _linked_fn_resource_0_mjs_t2p_call_66591____6d34c5767f, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_66591____6d34c5767f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_66591____6d34c5767f = True
    with state._heap.frame(state, (local_t2p_l8554_dd6d9089eb_0, local_t2p_l8555_9d5322d3ae_1, local_t2p_l8556_adf33a457f_2, local_t2p_l8557_af953ecad7_3, local_t2p_l8558_f8c64aa524_4, local_t2p_l8559_78b26d2e27_5, local_t2p_l8560_9c0e0261b8_6, local_t2p_l8561_2c643cedb0_7, local_t2p_l8562_3f5d0bc098_8, local_t2p_l8563_6b0636e79c_9, local_t2p_l8564_768d94ad2c_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l8554_dd6d9089eb_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8555_9d5322d3ae_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8556_adf33a457f_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8557_af953ecad7_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8558_f8c64aa524_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8559_78b26d2e27_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8560_9c0e0261b8_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8561_2c643cedb0_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l8563_6b0636e79c_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l8562_3f5d0bc098_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l8564_768d94ad2c_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_method_66591____7a369ed840(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_68073____30320e847a = False
def fn_resource_0_mjs_t2p_call_68073____30320e847a(state, local_t2p_l8819_be0f670f50_0, local_t2p_l8820_bec377c6b3_1, local_t2p_l8821_6e3f2eda89_2, local_t2p_l8822_08008b37f9_3, local_t2p_l8823_f0cfc2da65_4, local_t2p_l8824_bb9588b6ae_5, local_t2p_l8825_561c89f153_6):
    "Generated function: fn_resource_0_mjs_t2p_call_68073____30320e847a"
    global _linked_fn_resource_0_mjs_t2p_call_68073____30320e847a, unit_48257737a064
    if not _linked_fn_resource_0_mjs_t2p_call_68073____30320e847a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        _linked_fn_resource_0_mjs_t2p_call_68073____30320e847a = True
    with state._heap.frame(state, (local_t2p_l8819_be0f670f50_0, local_t2p_l8820_bec377c6b3_1, local_t2p_l8821_6e3f2eda89_2, local_t2p_l8822_08008b37f9_3, local_t2p_l8823_f0cfc2da65_4, local_t2p_l8824_bb9588b6ae_5, local_t2p_l8825_561c89f153_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8819_be0f670f50_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8820_bec377c6b3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8821_6e3f2eda89_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8825_561c89f153_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8822_08008b37f9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8823_f0cfc2da65_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_68073____6037cb9085(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_method_68798____043bcb2533 = False
def fn_resource_0_mjs_t2p_method_68798____043bcb2533(state, local_t2p_l8916_5d24e50c84_0, local_t2p_l8917_b15abe6ca4_1, local_t2p_l8918_dd96bd43fa_2, local_t2p_l8919_3f4ba38eb8_3, local_t2p_l8920_3bfe4c911d_4, local_t2p_l8921_9780b84d28_5, local_t2p_l8922_7eba133253_6, local_t2p_l8923_0df9e52ff4_7, local_t2p_l8924_92e45c30b9_8, local_t2p_l8925_74c0b66180_9, local_t2p_l8926_78c1af619a_10):
    "Generated function: fn_resource_0_mjs_t2p_method_68798____043bcb2533"
    global _linked_fn_resource_0_mjs_t2p_method_68798____043bcb2533, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_68798____043bcb2533:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_68798____043bcb2533 = True
    with state._heap.frame(state, (local_t2p_l8916_5d24e50c84_0, local_t2p_l8917_b15abe6ca4_1, local_t2p_l8918_dd96bd43fa_2, local_t2p_l8919_3f4ba38eb8_3, local_t2p_l8920_3bfe4c911d_4, local_t2p_l8921_9780b84d28_5, local_t2p_l8922_7eba133253_6, local_t2p_l8923_0df9e52ff4_7, local_t2p_l8924_92e45c30b9_8, local_t2p_l8925_74c0b66180_9, local_t2p_l8926_78c1af619a_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l8924_92e45c30b9_8.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("_core")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l8927_e51144f187_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l8927_e51144f187_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l8927_e51144f187_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "entries"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l8928_d7a5cbbf29_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l8928_d7a5cbbf29_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8927_e51144f187_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8928_d7a5cbbf29_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l8929_367ca70519_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l8929_367ca70519_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l8929_367ca70519_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l8927_e51144f187_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l8928_d7a5cbbf29_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l8926_78c1af619a_10.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l8930_a5f039ebb3_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l8930_a5f039ebb3_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_31, value_33, value_35, value_42)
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_resource_0_mjs_t2p_call_69140____943b8931d7 = False
def fn_resource_0_mjs_t2p_call_69140____943b8931d7(state, local_t2p_l9164_624d10dd62_0, local_t2p_l9165_861c2a3722_1, local_t2p_l9166_20c952cb08_2, local_t2p_l9167_99a3a9db11_3, local_t2p_l9168_e6e9b75ae8_4, local_t2p_l9169_207db8dc79_5, local_t2p_l9170_a2156f9dcc_6, local_t2p_l9171_34df25cc0a_7, local_t2p_l9172_ee85a8db4e_8, local_t2p_l9173_74ced12a2b_9, local_t2p_l9174_10fac6f855_10):
    "Generated function: fn_resource_0_mjs_t2p_call_69140____943b8931d7"
    global _linked_fn_resource_0_mjs_t2p_call_69140____943b8931d7, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_69140____943b8931d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_69140____943b8931d7 = True
    with state._heap.frame(state, (local_t2p_l9164_624d10dd62_0, local_t2p_l9165_861c2a3722_1, local_t2p_l9166_20c952cb08_2, local_t2p_l9167_99a3a9db11_3, local_t2p_l9168_e6e9b75ae8_4, local_t2p_l9169_207db8dc79_5, local_t2p_l9170_a2156f9dcc_6, local_t2p_l9171_34df25cc0a_7, local_t2p_l9172_ee85a8db4e_8, local_t2p_l9173_74ced12a2b_9, local_t2p_l9174_10fac6f855_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9164_624d10dd62_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9165_861c2a3722_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9166_20c952cb08_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9167_99a3a9db11_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9168_e6e9b75ae8_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9169_207db8dc79_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9170_a2156f9dcc_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9171_34df25cc0a_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9173_74ced12a2b_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9172_ee85a8db4e_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9174_10fac6f855_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9174_10fac6f855_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_method_69140____79257254a1(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41)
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

_linked_fn_resource_0_mjs_t2p_fn_71067____d4461465d9 = False
def fn_resource_0_mjs_t2p_fn_71067____d4461465d9(state, local_t2p_l9391_e08bbde2fe_0, local_t2p_l9392_b9740d91db_1, local_t2p_l9393_acc38548a2_2, local_t2p_l9394_a7b76eefe1_3, local_t2p_l9395_c8aff6b44d_4, local_t2p_l9396_a8db7fbeb2_5, local_t2p_l9397_ec00732645_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_71067____d4461465d9"
    global _linked_fn_resource_0_mjs_t2p_fn_71067____d4461465d9, unit_3d0c4d3b503e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_71067____d4461465d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_71067____d4461465d9 = True
    with state._heap.frame(state, (local_t2p_l9391_e08bbde2fe_0, local_t2p_l9392_b9740d91db_1, local_t2p_l9393_acc38548a2_2, local_t2p_l9394_a7b76eefe1_3, local_t2p_l9395_c8aff6b44d_4, local_t2p_l9396_a8db7fbeb2_5, local_t2p_l9397_ec00732645_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l9396_a8db7fbeb2_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("store")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = 0.0
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_13,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_15)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_12, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_21)
                if value_22:
                    with _roots.heap.scope_context:
                        try:
                            value_24 = 0.0
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_24,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_26)
                        value_27 = value_26
                    value_23 = value_27
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l9392_b9740d91db_1.get()
                            local_t2p_l9398_852eeb20cc_28 = value_28
                            _roots.scopes[-1].append(local_t2p_l9398_852eeb20cc_28)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l9398_852eeb20cc_28
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = "resolveStore"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_32,))
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_31, value_34)
                            _stmt_stack[-1].append(value_35)
                            local_t2p_l9399_b0c0ad2c9e_35 = value_35
                            _roots.scopes[-1].append(local_t2p_l9399_b0c0ad2c9e_35)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l9398_852eeb20cc_28
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l9399_b0c0ad2c9e_35
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_38, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l9400_17ee4cb310_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l9400_17ee4cb310_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = local_t2p_l9400_17ee4cb310_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l9398_852eeb20cc_28
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l9399_b0c0ad2c9e_35
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l9396_a8db7fbeb2_5.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("store")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l9397_ec00732645_6.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _roots.keep(_Vector([value_53, value_55], 2))
                                local_t2p_l9401_495499a7ae_56 = _roots.bind(_Cell(value_56))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l9401_495499a7ae_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_44, value_46, value_48, value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = value_61
                    value_23 = value_62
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

_linked_fn_resource_0_mjs_t2p_fn_71299____3cfcff6de8 = False
def fn_resource_0_mjs_t2p_fn_71299____3cfcff6de8(state, local_t2p_l9426_309ce28906_0, local_t2p_l9427_e95af8c87a_1, local_t2p_l9428_467a5685fd_2, local_t2p_l9429_d3fe0a2a07_3, local_t2p_l9430_0c6f4c71c1_4, local_t2p_l9431_8f6bd57582_5, local_t2p_l9432_7e84fb70c5_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_71299____3cfcff6de8"
    global _linked_fn_resource_0_mjs_t2p_fn_71299____3cfcff6de8, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_71299____3cfcff6de8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_71299____3cfcff6de8 = True
    with state._heap.frame(state, (local_t2p_l9426_309ce28906_0, local_t2p_l9427_e95af8c87a_1, local_t2p_l9428_467a5685fd_2, local_t2p_l9429_d3fe0a2a07_3, local_t2p_l9430_0c6f4c71c1_4, local_t2p_l9431_8f6bd57582_5, local_t2p_l9432_7e84fb70c5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l9427_e95af8c87a_1.get()
                        local_t2p_l9433_474d937c11_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l9433_474d937c11_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l9433_474d937c11_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "retainFactoryOccurrence"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l9434_cf8294f16d_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l9434_cf8294f16d_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l9433_474d937c11_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l9434_cf8294f16d_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l9435_c17af80c03_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l9435_c17af80c03_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l9435_c17af80c03_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l9433_474d937c11_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l9434_cf8294f16d_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l9431_8f6bd57582_5.get()
                            value_30 = _Cell(value_29)
                            value_31 = local_t2p_l9432_7e84fb70c5_6.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_30, value_32], 2)
                            local_t2p_l9436_2e4dac4afd_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l9436_2e4dac4afd_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_85265____f1d2e57e8f = False
def fn_resource_0_mjs_t2p_method_85265____f1d2e57e8f(state, local_t2p_l10905_6b0dd99b99_0, local_t2p_l10906_6955f6c64a_1, local_t2p_l10907_5ccfd1d1ec_2, local_t2p_l10908_1ce8aa65f4_3, local_t2p_l10909_4fea027284_4, local_t2p_l10910_2f257e9f0c_5, local_t2p_l10911_e1a1b93a49_6, local_t2p_l10912_25aaa21389_7, local_t2p_l10913_31cf8a4755_8):
    "Generated function: fn_resource_0_mjs_t2p_method_85265____f1d2e57e8f"
    global _linked_fn_resource_0_mjs_t2p_method_85265____f1d2e57e8f, unit_05b0e11c6767, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_method_85265____f1d2e57e8f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_method_85265____f1d2e57e8f = True
    with state._heap.frame(state, (local_t2p_l10905_6b0dd99b99_0, local_t2p_l10906_6955f6c64a_1, local_t2p_l10907_5ccfd1d1ec_2, local_t2p_l10908_1ce8aa65f4_3, local_t2p_l10909_4fea027284_4, local_t2p_l10910_2f257e9f0c_5, local_t2p_l10911_e1a1b93a49_6, local_t2p_l10912_25aaa21389_7, local_t2p_l10913_31cf8a4755_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("page")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l10914_a0b38e57ea_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("mounted")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l10915_33de990a5b_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l10912_25aaa21389_7.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("disposed")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("Error")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(True)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            try:
                                value_28 = "renderer: cannot mount a disposed renderer"
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                                value_30 = _Cell(value_29)
                                value_31 = _Vector([value_30], 1)
                                local_t2p_l10916_3df2fe3a8d_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l10916_3df2fe3a8d_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_27, value_35)
                        _stmt_stack[-1].append(value_36)
                        raise _Thrown("_exception_1aae260824799b", value_36, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l10912_25aaa21389_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("current")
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
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("Error")
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(True)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        with _roots.heap.scope_context:
                            try:
                                value_57 = "renderer: application is already mounted"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_57,))
                                value_59 = _Cell(value_58)
                                value_60 = _Vector([value_59], 1)
                                local_t2p_l10917_a1ef680eac_60 = _roots.bind(_Cell(value_60))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_62 = _roots.keep(local_t2p_l10917_a1ef680eac_60)
                            value_63 = value_62
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_56, value_64)
                        _stmt_stack[-1].append(value_65)
                        raise _Thrown("_exception_1aae260824799b", value_65, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l10914_a0b38e57ea_12.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l10913_31cf8a4755_8.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("ownerDocument")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l10915_33de990a5b_16.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l10918_281c953dac_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l10918_281c953dac_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l10918_281c953dac_76
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("styles")
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l10910_2f257e9f0c_5.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l10914_a0b38e57ea_12.get()
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell("head")
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_88, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l10912_25aaa21389_7.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell("ctx")
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_93, value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell("modules")
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_96, value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _roots.keep(_Vector([value_91, value_99], 2))
                                local_t2p_l10919_1311bf2786_100 = _roots.bind(_Cell(value_100))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_102 = _roots.keep(local_t2p_l10919_1311bf2786_100)
                            value_103 = value_102
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_84, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_79, value_80, value_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l10918_281c953dac_76
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("errors")
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l10909_4fea027284_4.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        with _roots.heap.scope_context:
                            try:
                                value_115 = _Vector([], 0)
                                local_t2p_l10920_8c7348a692_115 = _roots.bind(_Cell(value_115))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_117 = _roots.keep(local_t2p_l10920_8c7348a692_115)
                            value_118 = value_117
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_114, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_109, value_110, value_121)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_123 = local_t2p_l10918_281c953dac_76
                    value_124 = value_123
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_127 = local_t2p_l10912_25aaa21389_7.get()
                        local_t2p_l10921_8f712997ab_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l10921_8f712997ab_127)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_129 = "current"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_129,))
                        local_t2p_l10922_b2b7e896ac_130 = value_130
                        _roots.scopes[-1].append(local_t2p_l10922_b2b7e896ac_130)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_132 = local_t2p_l10915_33de990a5b_16.get()
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                            _stmt_stack[-1].append(value_134)
                            local_t2p_l10923_41c8c39b42_134 = value_134
                            _roots.scopes[-1].append(local_t2p_l10923_41c8c39b42_134)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_136 = local_t2p_l10921_8f712997ab_127
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l10922_b2b7e896ac_130
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l10923_41c8c39b42_134
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(True)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_137, value_139, value_141, value_142)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_144 = local_t2p_l10923_41c8c39b42_134
                        value_145 = value_144
                    value_146 = _roots.keep(value_145)
            except (_Return, _Thrown) as _stmt_error:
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
                value_147 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_149 = _Cell("Portal")
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(False)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_149, value_150)
                                _stmt_stack[-1].append(value_151)
                                local_t2p_l10924_e1dfb0fd92_151 = _roots.bind(_Cell(value_151))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_153 = _Cell("root")
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(False)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_153, value_154)
                                _stmt_stack[-1].append(value_155)
                                local_t2p_l10925_3d453508ab_155 = _roots.bind(_Cell(value_155))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_157 = local_t2p_l10915_33de990a5b_16.get()
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _Cell("styles")
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_160, value_161)
                                        _stmt_stack[-1].append(value_162)
                                        local_t2p_l10926_87ca5ced5c_162 = value_162
                                        _roots.scopes[-1].append(local_t2p_l10926_87ca5ced5c_162)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_164 = local_t2p_l10926_87ca5ced5c_162
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = "mount"
                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_166,))
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_165, value_168)
                                        _stmt_stack[-1].append(value_169)
                                        local_t2p_l10927_27a1a363d1_169 = value_169
                                        _roots.scopes[-1].append(local_t2p_l10927_27a1a363d1_169)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_171 = local_t2p_l10926_87ca5ced5c_162
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = local_t2p_l10927_27a1a363d1_169
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_172, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        local_t2p_l10928_ce20754676_175 = value_175
                                        _roots.scopes[-1].append(local_t2p_l10928_ce20754676_175)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_177 = local_t2p_l10928_ce20754676_175
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = local_t2p_l10926_87ca5ced5c_162
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = local_t2p_l10927_27a1a363d1_169
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_183 = _Vector([], 0)
                                            local_t2p_l10929_74dbb828bc_183 = _roots.bind(_Cell(value_183))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_185 = _roots.keep(local_t2p_l10929_74dbb828bc_183)
                                        value_186 = value_185
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_178, value_180, value_182, value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = value_188
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_190 = local_t2p_l10924_e1dfb0fd92_151.get()
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = local_t2p_l10907_5ccfd1d1ec_2.get()
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_198 = local_t2p_l10914_a0b38e57ea_12.get()
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = _Cell(value_200)
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = _roots.keep(_Vector([value_201], 1))
                                        local_t2p_l10930_cdb293f558_202 = _roots.bind(_Cell(value_202))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_204 = _roots.keep(local_t2p_l10930_cdb293f558_202)
                                    value_205 = value_204
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = _Cell("createDocumentPortal")
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(True)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_195, value_197, value_206, value_207, value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_210)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_212 = local_t2p_l10915_33de990a5b_16.get()
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                                        _stmt_stack[-1].append(value_214)
                                        local_t2p_l10931_6d97256fc1_214 = value_214
                                        _roots.scopes[-1].append(local_t2p_l10931_6d97256fc1_214)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_216 = "releaseDocumentProps"
                                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_216,))
                                        local_t2p_l10932_266a4a3df2_217 = value_217
                                        _roots.scopes[-1].append(local_t2p_l10932_266a4a3df2_217)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_219():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_220 = local_t2p_l10912_25aaa21389_7.get()
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = _Cell("ctx")
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_221, value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = _Cell("slots")
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_224, value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        local_t2p_l10933_61e0a1ab9b_226 = value_226
                                                        _roots.scopes[-1].append(local_t2p_l10933_61e0a1ab9b_226)
                                                    with _roots.heap.statement_context:
                                                        value_228 = local_t2p_l10933_61e0a1ab9b_226
                                                        value_229 = _Cell(value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = "provideRoot"
                                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_230,))
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_229, value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        local_t2p_l10934_239c04074c_233 = value_233
                                                        _roots.scopes[-1].append(local_t2p_l10934_239c04074c_233)
                                                    with _roots.heap.statement_context:
                                                        value_235 = local_t2p_l10933_61e0a1ab9b_226
                                                        value_236 = _Cell(value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = local_t2p_l10934_239c04074c_233
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_236, value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        local_t2p_l10935_ed7e52bf7a_239 = value_239
                                                        _roots.scopes[-1].append(local_t2p_l10935_ed7e52bf7a_239)
                                                    value_241 = local_t2p_l10935_ed7e52bf7a_239
                                                    value_242 = _Cell(value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = local_t2p_l10933_61e0a1ab9b_226
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l10934_239c04074c_233
                                                    value_246 = _Cell(value_245)
                                                    _stmt_stack[-1].append(value_246)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_247 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                    _stmt_stack[-1].append(value_247)
                                                                    local_t2p_l10936_90f31e322f_247 = value_247
                                                                    _roots.scopes[-1].append(local_t2p_l10936_90f31e322f_247)
                                                                with _roots.heap.statement_context:
                                                                    value_249 = local_t2p_l10936_90f31e322f_247
                                                                    value_250 = _Cell(value_249)
                                                                    _stmt_stack[-1].append(value_250)
                                                                    value_251 = _Cell("props")
                                                                    _stmt_stack[-1].append(value_251)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_252 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                            _stmt_stack[-1].append(value_252)
                                                                            local_t2p_l10937_280d6c0622_252 = value_252
                                                                            _roots.scopes[-1].append(local_t2p_l10937_280d6c0622_252)
                                                                        with _roots.heap.statement_context:
                                                                            value_254 = local_t2p_l10937_280d6c0622_252
                                                                            value_255 = _Cell(value_254)
                                                                            _stmt_stack[-1].append(value_255)
                                                                            value_256 = _Cell("useDocumentPortal")
                                                                            _stmt_stack[-1].append(value_256)
                                                                            value_257 = _Cell("useDocumentPortal")
                                                                            _stmt_stack[-1].append(value_257)
                                                                            value_258 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_258)
                                                                            value_259 = _Cell("()=>Portal")
                                                                            _stmt_stack[-1].append(value_259)
                                                                            value_260 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_260)
                                                                            value_261 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_261)
                                                                            value_262 = local_t2p_l10905_6b0dd99b99_0.get()
                                                                            _stmt_stack[-1].append(value_262)
                                                                            value_263 = _Cell(value_262)
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = local_t2p_l10924_e1dfb0fd92_151.get()
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = _Cell(value_264)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            def value_266(capture0, capture1):
                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                    return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_85749____da3155cac8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                def clone():
                                                                                    value_267 = capture0.get()
                                                                                    value_268 = _Cell(value_267)
                                                                                    value_269 = capture1.get()
                                                                                    value_270 = _Cell(value_269)
                                                                                    return value_266(value_268, value_270)
                                                                                return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_85749____da3155cac8, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_85749____da3155cac8), (state, capture0, capture1,))
                                                                            value_271 = _roots.keep(value_266(value_263, value_265))
                                                                            value_272 = _Cell(value_271)
                                                                            _stmt_stack[-1].append(value_272)
                                                                            value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_257, value_258, value_259, value_260, value_261, value_272)
                                                                            _stmt_stack[-1].append(value_273)
                                                                            value_274 = _Cell(value_273)
                                                                            _stmt_stack[-1].append(value_274)
                                                                            value_275 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_255, value_256, value_274)
                                                                        with _roots.heap.statement_context:
                                                                            value_276 = local_t2p_l10937_280d6c0622_252
                                                                            value_277 = _Cell(value_276)
                                                                            _stmt_stack[-1].append(value_277)
                                                                            value_278 = _Cell("useDocumentViewport")
                                                                            _stmt_stack[-1].append(value_278)
                                                                            value_279 = local_t2p_l10908_1ce8aa65f4_3.get()
                                                                            _stmt_stack[-1].append(value_279)
                                                                            value_280 = _Cell(value_279)
                                                                            _stmt_stack[-1].append(value_280)
                                                                            value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_280)
                                                                            _stmt_stack[-1].append(value_281)
                                                                            value_282 = _Cell(value_281)
                                                                            _stmt_stack[-1].append(value_282)
                                                                            value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                            _stmt_stack[-1].append(value_283)
                                                                            value_284 = _Cell(value_283)
                                                                            _stmt_stack[-1].append(value_284)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_285 = local_t2p_l10914_a0b38e57ea_12.get()
                                                                                    _stmt_stack[-1].append(value_285)
                                                                                    value_286 = _Cell(value_285)
                                                                                    _stmt_stack[-1].append(value_286)
                                                                                    value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                                                                                    _stmt_stack[-1].append(value_287)
                                                                                    value_288 = _Cell(value_287)
                                                                                    _stmt_stack[-1].append(value_288)
                                                                                    value_289 = _roots.keep(_Vector([value_288], 1))
                                                                                    local_t2p_l10938_ed2fd4e1bc_289 = _roots.bind(_Cell(value_289))
                                                                                value_291 = _roots.keep(local_t2p_l10938_ed2fd4e1bc_289)
                                                                                value_292 = value_291
                                                                            value_293 = _Cell(value_292)
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = _Cell("bindDocumentViewport")
                                                                            _stmt_stack[-1].append(value_294)
                                                                            value_295 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_295)
                                                                            value_296 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_282, value_284, value_293, value_294, value_295)
                                                                            _stmt_stack[-1].append(value_296)
                                                                            value_297 = _Cell(value_296)
                                                                            _stmt_stack[-1].append(value_297)
                                                                            value_298 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_277, value_278, value_297)
                                                                        value_299 = local_t2p_l10937_280d6c0622_252
                                                                        value_300 = value_299
                                                                    value_301 = _Cell(value_300)
                                                                    _stmt_stack[-1].append(value_301)
                                                                    value_302 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_250, value_251, value_301)
                                                                value_303 = local_t2p_l10936_90f31e322f_247
                                                                value_304 = value_303
                                                            value_305 = _Cell(value_304)
                                                            _stmt_stack[-1].append(value_305)
                                                            value_306 = _roots.keep(_Vector([value_305], 1))
                                                            local_t2p_l10939_056f1383f9_306 = _roots.bind(_Cell(value_306))
                                                        value_308 = _roots.keep(local_t2p_l10939_056f1383f9_306)
                                                        value_309 = value_308
                                                    value_310 = _Cell(value_309)
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_242, value_244, value_246, value_310)
                                                    _stmt_stack[-1].append(value_311)
                                                    value_312 = value_311
                                                return value_312
                                            value_313 = _roots.keep(value_219())
                                            local_t2p_l10940_37abf047a2_313 = value_313
                                            _roots.scopes[-1].append(local_t2p_l10940_37abf047a2_313)
                                        _stmt_stack.append([])
                                        try:
                                            value_315 = local_t2p_l10931_6d97256fc1_214
                                            value_316 = _Cell(value_315)
                                            _stmt_stack[-1].append(value_316)
                                            value_317 = local_t2p_l10932_266a4a3df2_217
                                            value_318 = _Cell(value_317)
                                            _stmt_stack[-1].append(value_318)
                                            value_319 = local_t2p_l10940_37abf047a2_313
                                            value_320 = _Cell(value_319)
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = _Cell(True)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_316, value_318, value_320, value_321)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_323 = local_t2p_l10940_37abf047a2_313
                                        value_324 = value_323
                                    value_325 = _roots.keep(value_324)
                            with _roots.heap.statement_context:
                                value_326 = local_t2p_l10925_3d453508ab_155.get()
                                _stmt_stack[-1].append(value_326)
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = local_t2p_l10911_e1a1b93a49_6.get()
                                _stmt_stack[-1].append(value_328)
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329)
                                _stmt_stack[-1].append(value_330)
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_332)
                                value_333 = _Cell(value_332)
                                _stmt_stack[-1].append(value_333)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_334 = local_t2p_l10913_31cf8a4755_8.get()
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = _Cell(value_334)
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = local_t2p_l10906_6955f6c64a_1.get()
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = _Cell(value_336)
                                        _stmt_stack[-1].append(value_337)
                                        value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337)
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = _Cell(value_338)
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = _Cell(value_340)
                                        _stmt_stack[-1].append(value_341)
                                        def value_342():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_343 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                            _stmt_stack[-1].append(value_343)
                                                            local_t2p_l10941_44bf2639f2_343 = value_343
                                                            _roots.scopes[-1].append(local_t2p_l10941_44bf2639f2_343)
                                                        with _roots.heap.statement_context:
                                                            value_345 = local_t2p_l10941_44bf2639f2_343
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            value_347 = _Cell("ctx")
                                                            _stmt_stack[-1].append(value_347)
                                                            value_348 = local_t2p_l10912_25aaa21389_7.get()
                                                            _stmt_stack[-1].append(value_348)
                                                            value_349 = _Cell(value_348)
                                                            _stmt_stack[-1].append(value_349)
                                                            value_350 = _Cell("ctx")
                                                            _stmt_stack[-1].append(value_350)
                                                            value_351 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_349, value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = _Cell(value_351)
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_346, value_347, value_352)
                                                        value_354 = local_t2p_l10941_44bf2639f2_343
                                                        value_355 = value_354
                                                    value_356 = _Cell(value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = _roots.keep(_Vector([value_356], 1))
                                                    local_t2p_l10942_2440e2d8d9_357 = _roots.bind(_Cell(value_357))
                                                value_359 = _roots.keep(local_t2p_l10942_2440e2d8d9_357)
                                                value_360 = value_359
                                            return value_360
                                        value_361 = _roots.keep(value_342())
                                        value_362 = _Cell(value_361)
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = _Cell("buildRenderApp")
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = _Cell(True)
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_339, value_341, value_362, value_363, value_364)
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = _Cell(value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = local_t2p_l10915_33de990a5b_16.get()
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = _Cell(value_367)
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = _Cell(value_369)
                                        _stmt_stack[-1].append(value_370)
                                        value_371 = _Cell("errors")
                                        _stmt_stack[-1].append(value_371)
                                        value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_370, value_371)
                                        _stmt_stack[-1].append(value_372)
                                        value_373 = _Cell(value_372)
                                        _stmt_stack[-1].append(value_373)
                                        value_374 = _roots.keep(_Vector([value_335, value_366, value_373], 3))
                                        local_t2p_l10943_28d4f45003_374 = _roots.bind(_Cell(value_374))
                                    value_376 = _roots.keep(local_t2p_l10943_28d4f45003_374)
                                    value_377 = value_376
                                value_378 = _Cell(value_377)
                                _stmt_stack[-1].append(value_378)
                                value_379 = _Cell("mountApp")
                                _stmt_stack[-1].append(value_379)
                                value_380 = _Cell(True)
                                _stmt_stack[-1].append(value_380)
                                value_381 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_331, value_333, value_378, value_379, value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = _Cell(value_381)
                                _stmt_stack[-1].append(value_382)
                                value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_327, value_382)
                            with _roots.heap.statement_context:
                                value_384 = local_t2p_l10912_25aaa21389_7.get()
                                _stmt_stack[-1].append(value_384)
                                value_385 = _Cell(value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = _Cell("current")
                                _stmt_stack[-1].append(value_386)
                                value_387 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_385, value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = _Cell(value_387)
                                _stmt_stack[-1].append(value_388)
                                value_389 = local_t2p_l10915_33de990a5b_16.get()
                                _stmt_stack[-1].append(value_389)
                                value_390 = _Cell(value_389)
                                _stmt_stack[-1].append(value_390)
                                value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390)
                                _stmt_stack[-1].append(value_391)
                                value_392 = _Cell(value_391)
                                _stmt_stack[-1].append(value_392)
                                value_393 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_388, value_392)
                                value_394 = not (value_393)
                                value_395 = value_394
                                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_395,))
                                _stmt_stack[-1].append(value_396)
                                value_397 = _Cell(value_396)
                                _stmt_stack[-1].append(value_397)
                                value_398 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_397)
                                if value_398:
                                    with _roots.heap.statement_context:
                                        def value_399():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_400 = local_t2p_l10915_33de990a5b_16.get()
                                                    _stmt_stack[-1].append(value_400)
                                                    value_401 = _Cell(value_400)
                                                    _stmt_stack[-1].append(value_401)
                                                    value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401)
                                                    _stmt_stack[-1].append(value_402)
                                                    value_403 = _Cell(value_402)
                                                    _stmt_stack[-1].append(value_403)
                                                    value_404 = _Cell("errors")
                                                    _stmt_stack[-1].append(value_404)
                                                    value_405 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_403, value_404)
                                                    _stmt_stack[-1].append(value_405)
                                                    local_t2p_l10944_0772d5d5ba_405 = value_405
                                                    _roots.scopes[-1].append(local_t2p_l10944_0772d5d5ba_405)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_407 = local_t2p_l10944_0772d5d5ba_405
                                                    value_408 = _Cell(value_407)
                                                    _stmt_stack[-1].append(value_408)
                                                    value_409 = "run"
                                                    value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_409,))
                                                    _stmt_stack[-1].append(value_410)
                                                    value_411 = _Cell(value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_408, value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    local_t2p_l10945_406778face_412 = value_412
                                                    _roots.scopes[-1].append(local_t2p_l10945_406778face_412)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_414 = local_t2p_l10944_0772d5d5ba_405
                                                    value_415 = _Cell(value_414)
                                                    _stmt_stack[-1].append(value_415)
                                                    value_416 = local_t2p_l10945_406778face_412
                                                    value_417 = _Cell(value_416)
                                                    _stmt_stack[-1].append(value_417)
                                                    value_418 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_415, value_417)
                                                    _stmt_stack[-1].append(value_418)
                                                    local_t2p_l10946_76a60fbfc2_418 = value_418
                                                    _roots.scopes[-1].append(local_t2p_l10946_76a60fbfc2_418)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_420 = local_t2p_l10946_76a60fbfc2_418
                                                value_421 = _Cell(value_420)
                                                _stmt_stack[-1].append(value_421)
                                                value_422 = local_t2p_l10944_0772d5d5ba_405
                                                value_423 = _Cell(value_422)
                                                _stmt_stack[-1].append(value_423)
                                                value_424 = local_t2p_l10945_406778face_412
                                                value_425 = _Cell(value_424)
                                                _stmt_stack[-1].append(value_425)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_426 = _Cell("")
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = _Cell("()=>{root.unmount()}")
                                                        _stmt_stack[-1].append(value_428)
                                                        value_429 = _Cell(False)
                                                        _stmt_stack[-1].append(value_429)
                                                        value_430 = _Cell(True)
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = local_t2p_l10905_6b0dd99b99_0.get()
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = _Cell(value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        value_433 = local_t2p_l10925_3d453508ab_155.get()
                                                        _stmt_stack[-1].append(value_433)
                                                        value_434 = _Cell(value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        def value_435(capture0, capture1):
                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_85933____ffd5926934(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_436 = capture0.get()
                                                                value_437 = _Cell(value_436)
                                                                value_438 = capture1.get()
                                                                value_439 = _Cell(value_438)
                                                                return value_435(value_437, value_439)
                                                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_85933____ffd5926934, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_85933____ffd5926934), (state, capture0, capture1,))
                                                        value_440 = _roots.keep(value_435(value_432, value_434))
                                                        value_441 = _Cell(value_440)
                                                        _stmt_stack[-1].append(value_441)
                                                        value_442 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_426, value_427, value_428, value_429, value_430, value_441)
                                                        _stmt_stack[-1].append(value_442)
                                                        value_443 = _Cell(value_442)
                                                        _stmt_stack[-1].append(value_443)
                                                        value_444 = _roots.keep(_Vector([value_443], 1))
                                                        local_t2p_l10947_3f12a48df0_444 = _roots.bind(_Cell(value_444))
                                                    value_446 = _roots.keep(local_t2p_l10947_3f12a48df0_444)
                                                    value_447 = value_446
                                                value_448 = _Cell(value_447)
                                                _stmt_stack[-1].append(value_448)
                                                value_449 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_421, value_423, value_425, value_448)
                                                _stmt_stack[-1].append(value_449)
                                                value_450 = value_449
                                            return value_450
                                        value_451 = _roots.keep(value_399())
                                    _stmt_stack.append([])
                                    try:
                                        value_452 = _Cell("Error")
                                        _stmt_stack[-1].append(value_452)
                                        value_453 = _Cell(True)
                                        _stmt_stack[-1].append(value_453)
                                        value_454 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_452, value_453)
                                        _stmt_stack[-1].append(value_454)
                                        value_455 = _Cell(value_454)
                                        _stmt_stack[-1].append(value_455)
                                        def value_456():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_457 = "renderer: disposed during application mount"
                                                    value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_457,))
                                                    value_459 = _Cell(value_458)
                                                    value_460 = _Vector([value_459], 1)
                                                    local_t2p_l10948_f72282cabf_460 = _roots.bind(_Cell(value_460))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_462 = _roots.keep(local_t2p_l10948_f72282cabf_460)
                                                value_463 = value_462
                                            return value_463
                                        value_464 = _roots.keep(value_456())
                                        value_465 = _Cell(value_464)
                                        _stmt_stack[-1].append(value_465)
                                        value_466 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_455, value_465)
                                        _stmt_stack[-1].append(value_466)
                                        raise _Thrown("_exception_1aae260824799b", value_466, True)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_467 = local_t2p_l10915_33de990a5b_16.get()
                                        _stmt_stack[-1].append(value_467)
                                        value_468 = _Cell(value_467)
                                        _stmt_stack[-1].append(value_468)
                                        value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468)
                                        _stmt_stack[-1].append(value_469)
                                        local_t2p_l10949_1ba10183fb_469 = value_469
                                        _roots.scopes[-1].append(local_t2p_l10949_1ba10183fb_469)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_471 = "root"
                                        value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_471,))
                                        local_t2p_l10950_a73436e632_472 = value_472
                                        _roots.scopes[-1].append(local_t2p_l10950_a73436e632_472)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_474 = local_t2p_l10925_3d453508ab_155.get()
                                            _stmt_stack[-1].append(value_474)
                                            value_475 = _Cell(value_474)
                                            _stmt_stack[-1].append(value_475)
                                            value_476 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_475)
                                            _stmt_stack[-1].append(value_476)
                                            local_t2p_l10951_0f211192c0_476 = value_476
                                            _roots.scopes[-1].append(local_t2p_l10951_0f211192c0_476)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_478 = local_t2p_l10949_1ba10183fb_469
                                            value_479 = _Cell(value_478)
                                            _stmt_stack[-1].append(value_479)
                                            value_480 = local_t2p_l10950_a73436e632_472
                                            value_481 = _Cell(value_480)
                                            _stmt_stack[-1].append(value_481)
                                            value_482 = local_t2p_l10951_0f211192c0_476
                                            value_483 = _Cell(value_482)
                                            _stmt_stack[-1].append(value_483)
                                            value_484 = _Cell(True)
                                            _stmt_stack[-1].append(value_484)
                                            value_485 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_479, value_481, value_483, value_484)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_486 = local_t2p_l10951_0f211192c0_476
                                        value_487 = value_486
                                    value_488 = _roots.keep(value_487)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_148:
                        if value_148.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l10952_264136c136_488 = _roots.bind(_Cell(value_148.value))
                                with _roots.heap.statement_context:
                                    value_490 = None
                                    try:
                                        try:
                                            def value_492():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_493 = local_t2p_l10912_25aaa21389_7.get()
                                                            local_t2p_l10953_f482536d1f_493 = value_493
                                                            _roots.scopes[-1].append(local_t2p_l10953_f482536d1f_493)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_495 = local_t2p_l10953_f482536d1f_493
                                                            value_496 = _Cell(value_495)
                                                            _stmt_stack[-1].append(value_496)
                                                            value_497 = "unmount"
                                                            value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_497,))
                                                            _stmt_stack[-1].append(value_498)
                                                            value_499 = _Cell(value_498)
                                                            _stmt_stack[-1].append(value_499)
                                                            value_500 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_496, value_499)
                                                            _stmt_stack[-1].append(value_500)
                                                            local_t2p_l10954_9f4a77600a_500 = value_500
                                                            _roots.scopes[-1].append(local_t2p_l10954_9f4a77600a_500)
                                                        with _roots.heap.statement_context:
                                                            value_502 = local_t2p_l10953_f482536d1f_493
                                                            value_503 = _Cell(value_502)
                                                            _stmt_stack[-1].append(value_503)
                                                            value_504 = local_t2p_l10954_9f4a77600a_500
                                                            value_505 = _Cell(value_504)
                                                            _stmt_stack[-1].append(value_505)
                                                            value_506 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_503, value_505)
                                                            _stmt_stack[-1].append(value_506)
                                                            local_t2p_l10955_dc4396b00f_506 = value_506
                                                            _roots.scopes[-1].append(local_t2p_l10955_dc4396b00f_506)
                                                        value_508 = local_t2p_l10955_dc4396b00f_506
                                                        value_509 = _Cell(value_508)
                                                        _stmt_stack[-1].append(value_509)
                                                        value_510 = local_t2p_l10953_f482536d1f_493
                                                        value_511 = _Cell(value_510)
                                                        _stmt_stack[-1].append(value_511)
                                                        value_512 = local_t2p_l10954_9f4a77600a_500
                                                        value_513 = _Cell(value_512)
                                                        _stmt_stack[-1].append(value_513)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_514 = local_t2p_l10915_33de990a5b_16.get()
                                                                _stmt_stack[-1].append(value_514)
                                                                value_515 = _Cell(value_514)
                                                                _stmt_stack[-1].append(value_515)
                                                                value_516 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_515)
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = _Cell(value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = _roots.keep(_Vector([value_517], 1))
                                                                local_t2p_l10956_71cbab03a4_518 = _roots.bind(_Cell(value_518))
                                                            value_520 = _roots.keep(local_t2p_l10956_71cbab03a4_518)
                                                            value_521 = value_520
                                                        value_522 = _Cell(value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        value_523 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_509, value_511, value_513, value_522)
                                                        _stmt_stack[-1].append(value_523)
                                                        value_524 = value_523
                                            value_492()
                                        except _Thrown as value_491:
                                            if value_491.type_key == "_exception_1aae260824799b":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l10957_75a51777e0_524 = _roots.bind(_Cell(value_491.value))
                                                    with _roots.heap.statement_context:
                                                        value_526 = _Cell("AggregateError")
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = _Cell(True)
                                                        _stmt_stack[-1].append(value_527)
                                                        value_528 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_526, value_527)
                                                        _stmt_stack[-1].append(value_528)
                                                        value_529 = _Cell(value_528)
                                                        _stmt_stack[-1].append(value_529)
                                                        def value_530():
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_531 = local_t2p_l10952_264136c136_488.get()
                                                                            value_532 = _Cell(value_531)
                                                                            value_533 = local_t2p_l10957_75a51777e0_524.get()
                                                                            value_534 = _Cell(value_533)
                                                                            value_535 = _Vector([value_532, value_534], 2)
                                                                            local_t2p_l10958_0eaecca79b_535 = _roots.bind(_Cell(value_535))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_537 = _roots.keep(local_t2p_l10958_0eaecca79b_535)
                                                                        value_538 = value_537
                                                                    value_539 = _Cell(value_538)
                                                                    _stmt_stack[-1].append(value_539)
                                                                    value_540 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_539)
                                                                    _stmt_stack[-1].append(value_540)
                                                                    value_541 = _Cell(value_540)
                                                                    _stmt_stack[-1].append(value_541)
                                                                    value_542 = "renderer: mount and cleanup failed"
                                                                    value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_542,))
                                                                    _stmt_stack[-1].append(value_543)
                                                                    value_544 = _Cell(value_543)
                                                                    _stmt_stack[-1].append(value_544)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_545 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                            _stmt_stack[-1].append(value_545)
                                                                            local_t2p_l10959_ead0babd4a_545 = value_545
                                                                            _roots.scopes[-1].append(local_t2p_l10959_ead0babd4a_545)
                                                                        with _roots.heap.statement_context:
                                                                            value_547 = local_t2p_l10959_ead0babd4a_545
                                                                            value_548 = _Cell(value_547)
                                                                            _stmt_stack[-1].append(value_548)
                                                                            value_549 = _Cell("cause")
                                                                            _stmt_stack[-1].append(value_549)
                                                                            value_550 = local_t2p_l10952_264136c136_488.get()
                                                                            _stmt_stack[-1].append(value_550)
                                                                            value_551 = _Cell(value_550)
                                                                            _stmt_stack[-1].append(value_551)
                                                                            value_552 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_548, value_549, value_551)
                                                                        value_553 = local_t2p_l10959_ead0babd4a_545
                                                                        value_554 = value_553
                                                                    value_555 = _Cell(value_554)
                                                                    _stmt_stack[-1].append(value_555)
                                                                    value_556 = _roots.keep(_Vector([value_541, value_544, value_555], 3))
                                                                    local_t2p_l10960_abe884cfb2_556 = _roots.bind(_Cell(value_556))
                                                                value_558 = _roots.keep(local_t2p_l10960_abe884cfb2_556)
                                                                value_559 = value_558
                                                            return value_559
                                                        value_560 = _roots.keep(value_530())
                                                        value_561 = _Cell(value_560)
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_529, value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        raise _Thrown("_exception_1aae260824799b", value_562, True)
                                            else:
                                                raise
                                    except BaseException as value_491:
                                        value_490 = value_491
                                    if not isinstance(value_490, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_490):
                                                pass
                                        except BaseException as value_491:
                                            value_490 = value_491
                                    if value_490 is not None:
                                        raise value_490
                                _stmt_stack.append([])
                                try:
                                    value_563 = local_t2p_l10952_264136c136_488.get()
                                    _stmt_stack[-1].append(value_563)
                                    raise _Thrown("_exception_1aae260824799b", value_563, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_148:
                    value_147 = value_148
                if not isinstance(value_147, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_147):
                            pass
                    except BaseException as value_148:
                        value_147 = value_148
                if value_147 is not None:
                    raise value_147
            _stmt_stack.append([])
            try:
                value_564 = _Cell("")
                _stmt_stack[-1].append(value_564)
                value_565 = _Cell(0.0)
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell("()=>{this.unmount(mounted)}")
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell(False)
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell(True)
                _stmt_stack[-1].append(value_568)
                value_569 = local_t2p_l10905_6b0dd99b99_0.get()
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = local_t2p_l10912_25aaa21389_7.get()
                _stmt_stack[-1].append(value_571)
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                value_573 = local_t2p_l10915_33de990a5b_16.get()
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                def value_575(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_86211____fe6b68c464(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_576 = capture0.get()
                        value_577 = _Cell(value_576)
                        value_578 = capture1.get()
                        value_579 = _storage._copy_1aae260824799b(value_578, True)
                        value_580 = _Cell(value_579)
                        value_581 = capture2.get()
                        value_582 = _Cell(value_581)
                        return value_575(value_577, value_580, value_582)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_86211____fe6b68c464, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_86211____fe6b68c464), (state, capture0, capture1, capture2,))
                value_583 = _roots.keep(value_575(value_570, value_572, value_574))
                value_584 = _Cell(value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_564, value_565, value_566, value_567, value_568, value_584)
                _stmt_stack[-1].append(value_585)
                raise _Return(value_585)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_586)
                raise _Return(value_586)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_85265____e53182ad09 = False
def fn_resource_0_mjs_t2p_call_85265____e53182ad09(state, local_t2p_l10961_457e4c8371_0, local_t2p_l10962_7f1a9838dc_1, local_t2p_l10963_0ee733e884_2, local_t2p_l10964_573bc28662_3, local_t2p_l10965_8221dadab7_4, local_t2p_l10966_df2a2d54e1_5, local_t2p_l10967_477632d4fe_6, local_t2p_l10968_6a74e495af_7, local_t2p_l10969_f927b9b55b_8):
    "Generated function: fn_resource_0_mjs_t2p_call_85265____e53182ad09"
    global _linked_fn_resource_0_mjs_t2p_call_85265____e53182ad09, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_85265____e53182ad09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_85265____e53182ad09 = True
    with state._heap.frame(state, (local_t2p_l10961_457e4c8371_0, local_t2p_l10962_7f1a9838dc_1, local_t2p_l10963_0ee733e884_2, local_t2p_l10964_573bc28662_3, local_t2p_l10965_8221dadab7_4, local_t2p_l10966_df2a2d54e1_5, local_t2p_l10967_477632d4fe_6, local_t2p_l10968_6a74e495af_7, local_t2p_l10969_f927b9b55b_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10961_457e4c8371_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10962_7f1a9838dc_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10963_0ee733e884_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10964_573bc28662_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10965_8221dadab7_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10966_df2a2d54e1_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10967_477632d4fe_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10968_6a74e495af_7.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10969_f927b9b55b_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_resource_0_mjs_t2p_method_85265____f1d2e57e8f(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_86239____0e9f8aa7cd = False
def fn_resource_0_mjs_t2p_method_86239____0e9f8aa7cd(state, local_t2p_l10970_1990701354_0, local_t2p_l10971_a19199d422_1, local_t2p_l10972_9ad71b7c8c_2, local_t2p_l10973_0295534820_3, local_t2p_l10974_1b2aace083_4, local_t2p_l10975_5a95fe33d1_5, local_t2p_l10976_6f00eced28_6, local_t2p_l10977_a08e4aa478_7):
    "Generated function: fn_resource_0_mjs_t2p_method_86239____0e9f8aa7cd"
    global _linked_fn_resource_0_mjs_t2p_method_86239____0e9f8aa7cd, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_86239____0e9f8aa7cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_86239____0e9f8aa7cd = True
    with state._heap.frame(state, (local_t2p_l10970_1990701354_0, local_t2p_l10971_a19199d422_1, local_t2p_l10972_9ad71b7c8c_2, local_t2p_l10973_0295534820_3, local_t2p_l10974_1b2aace083_4, local_t2p_l10975_5a95fe33d1_5, local_t2p_l10976_6f00eced28_6, local_t2p_l10977_a08e4aa478_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10977_a08e4aa478_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("disposed")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_13)
                if value_14:
                    try:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_15)
                        return value_15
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
                    try:
                        value_16 = local_t2p_l10977_a08e4aa478_7.get()
                        local_t2p_l10978_23c942749e_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l10978_23c942749e_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_18 = "disposed"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_18,))
                        local_t2p_l10979_be79cba6c1_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l10979_be79cba6c1_19)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_21 = True
                            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_21,))
                            local_t2p_l10980_25ea71043f_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l10980_25ea71043f_22)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l10978_23c942749e_16
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l10979_be79cba6c1_19
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l10980_25ea71043f_22
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_25, value_27, value_29, value_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = local_t2p_l10980_25ea71043f_22
                        value_33 = value_32
                    value_34 = _roots.keep(value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l10977_a08e4aa478_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("current")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = 0.0
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_40,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_39, value_44)
                value_46 = not (value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_51 = local_t2p_l10977_a08e4aa478_7.get()
                                local_t2p_l10981_d1dad9fa23_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l10981_d1dad9fa23_51)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l10981_d1dad9fa23_51
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = "unmount"
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_55,))
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_54, value_57)
                                _stmt_stack[-1].append(value_58)
                                local_t2p_l10982_feb2082898_58 = value_58
                                _roots.scopes[-1].append(local_t2p_l10982_feb2082898_58)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l10981_d1dad9fa23_51
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l10982_feb2082898_58
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_61, value_63)
                                _stmt_stack[-1].append(value_64)
                                local_t2p_l10983_d88ef2dfbf_64 = value_64
                                _roots.scopes[-1].append(local_t2p_l10983_d88ef2dfbf_64)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_66 = local_t2p_l10983_d88ef2dfbf_64
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l10981_d1dad9fa23_51
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l10982_feb2082898_58
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l10977_a08e4aa478_7.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell("current")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_73, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _roots.keep(_Vector([value_76], 1))
                                    local_t2p_l10984_b870bac4aa_77 = _roots.bind(_Cell(value_77))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_79 = _roots.keep(local_t2p_l10984_b870bac4aa_77)
                                value_80 = value_79
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_67, value_69, value_71, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = value_82
                    except (_Return, _Thrown) as _stmt_error:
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_86518____0d27fb139a = False
def fn_resource_0_mjs_t2p_call_86518____0d27fb139a(state, local_t2p_l11003_d7ce5a58dd_0, local_t2p_l11004_5d8375a6b9_1, local_t2p_l11005_dee5a66a2b_2, local_t2p_l11006_5e6e416ddb_3, local_t2p_l11007_3ac8785889_4, local_t2p_l11008_ee962d6653_5):
    "Generated function: fn_resource_0_mjs_t2p_call_86518____0d27fb139a"
    global _linked_fn_resource_0_mjs_t2p_call_86518____0d27fb139a, unit_891d62c5f64a
    if not _linked_fn_resource_0_mjs_t2p_call_86518____0d27fb139a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        _linked_fn_resource_0_mjs_t2p_call_86518____0d27fb139a = True
    with state._heap.frame(state, (local_t2p_l11003_d7ce5a58dd_0, local_t2p_l11004_5d8375a6b9_1, local_t2p_l11005_dee5a66a2b_2, local_t2p_l11006_5e6e416ddb_3, local_t2p_l11007_3ac8785889_4, local_t2p_l11008_ee962d6653_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11003_d7ce5a58dd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11004_5d8375a6b9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11008_ee962d6653_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11005_dee5a66a2b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l11006_5e6e416ddb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_86518____786fe8a46b(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_20762____943347be38 = False
def fn_resource_0_mjs_t2p_call_20762____943347be38(state, local_t2p_l11306_8da1a87006_0, local_t2p_l11307_9ce63b09f3_1, local_t2p_l11308_b109941e73_2, local_t2p_l11309_89c8c0fd1a_3, local_t2p_l11310_725e2fb508_4):
    "Generated function: fn_resource_0_mjs_t2p_call_20762____943347be38"
    global _linked_fn_resource_0_mjs_t2p_call_20762____943347be38, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_20762____943347be38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_20762____943347be38 = True
    with state._heap.frame(state, (local_t2p_l11306_8da1a87006_0, local_t2p_l11307_9ce63b09f3_1, local_t2p_l11308_b109941e73_2, local_t2p_l11309_89c8c0fd1a_3, local_t2p_l11310_725e2fb508_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11306_8da1a87006_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l11310_725e2fb508_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11307_9ce63b09f3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11308_b109941e73_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11310_725e2fb508_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_20762____c6b1f8d969(state, value_7, value_9, value_11, value_13, value_18)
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
