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
def fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3) -> None:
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
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l134_a802cd0be7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l134_a802cd0be7_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("factory_1127")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l135_096085a258_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l135_096085a258_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l135_096085a258_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "create"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l136_ae846fa7aa_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l135_096085a258_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l136_ae846fa7aa_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l137_81d478ef98_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l137_81d478ef98_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l137_81d478ef98_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l135_096085a258_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l136_ae846fa7aa_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l134_a802cd0be7_3.get()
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
                            local_t2p_l138_ca7e7b6362_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l138_ca7e7b6362_36)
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
                value_45 = local_t2p_l134_a802cd0be7_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l132_5f21fb8a24_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l133_93c8fd8dd5_2.get()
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
def fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd, unit_2a4ff9200202, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd = True
    with state._heap.frame(state, (local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l164_eedf7b2887_3.get()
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
                        value_10 = local_t2p_l164_eedf7b2887_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l161_56399994a4_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l162_8080691cd2_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l163_2b47db7f96_2.get()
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
                        value_28 = local_t2p_l164_eedf7b2887_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l161_56399994a4_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l162_8080691cd2_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l163_2b47db7f96_2.get()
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
def fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e(state, local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, local_t2p_l453_89415d9cf4_2, local_t2p_l454_5c168e2a85_3) -> None:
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
    with state._heap.frame(state, (local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, local_t2p_l453_89415d9cf4_2, local_t2p_l454_5c168e2a85_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l454_5c168e2a85_3.get()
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
                        local_t2p_l455_0676711305_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l455_0676711305_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l455_0676711305_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "throwIfAborted"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l456_b9221b7e47_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l456_b9221b7e47_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l455_0676711305_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l456_b9221b7e47_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l457_5c93c63624_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l457_5c93c63624_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l457_5c93c63624_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l455_0676711305_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l456_b9221b7e47_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l458_738c2d6f83_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l458_738c2d6f83_32)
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
                value_39 = local_t2p_l454_5c168e2a85_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l451_be64301109_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l452_bb5b1c697e_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l453_89415d9cf4_2.get()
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
def fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23(state, local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23, unit_0f7ae018257e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23 = True
    with state._heap.frame(state, (local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l470_0dc2b312c2_3.get()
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
                value_11 = local_t2p_l470_0dc2b312c2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l467_77efe3b9a4_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l468_2160f67ed6_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l469_aa49a37ac2_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4(state, local_t2p_l637_47b830c661_0, local_t2p_l638_6444e06f1d_1, local_t2p_l639_d53044111a_2, local_t2p_l640_85f8367caa_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4, unit_3d0c4d3b503e, unit_891d62c5f64a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4 = True
    with state._heap.frame(state, (local_t2p_l637_47b830c661_0, local_t2p_l638_6444e06f1d_1, local_t2p_l639_d53044111a_2, local_t2p_l640_85f8367caa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l640_85f8367caa_3.get()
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
                        value_10 = local_t2p_l640_85f8367caa_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l637_47b830c661_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l638_6444e06f1d_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l639_d53044111a_2.get()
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
                        value_28 = local_t2p_l640_85f8367caa_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l637_47b830c661_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l638_6444e06f1d_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l639_d53044111a_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5, unit_6f581fc356f0, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5 = True
    with state._heap.frame(state, (local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l661_e945fede9b_3.get()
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
                value_12 = local_t2p_l661_e945fede9b_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l658_63d3135f75_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l659_baca5b472a_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l660_4f8a1c8e3f_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329(state, local_t2p_l726_e7c44aaf9c_0, local_t2p_l727_e2574c6b2b_1, local_t2p_l728_caa1846780_2, local_t2p_l729_b24802e782_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329, unit_a28d0c353178, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329 = True
    with state._heap.frame(state, (local_t2p_l726_e7c44aaf9c_0, local_t2p_l727_e2574c6b2b_1, local_t2p_l728_caa1846780_2, local_t2p_l729_b24802e782_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l729_b24802e782_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l729_b24802e782_3.get()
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
                value_13 = local_t2p_l729_b24802e782_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l726_e7c44aaf9c_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l727_e2574c6b2b_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l728_caa1846780_2.get()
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
def fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1(state, local_t2p_l962_0bd80b9ec5_0, local_t2p_l963_56f6105e34_1, local_t2p_l964_7a71a6f838_2, local_t2p_l965_1be1a4cd78_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1, unit_2a4ff9200202, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1 = True
    with state._heap.frame(state, (local_t2p_l962_0bd80b9ec5_0, local_t2p_l963_56f6105e34_1, local_t2p_l964_7a71a6f838_2, local_t2p_l965_1be1a4cd78_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l965_1be1a4cd78_3.get()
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
                value_11 = local_t2p_l965_1be1a4cd78_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l962_0bd80b9ec5_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l963_56f6105e34_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l964_7a71a6f838_2.get()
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
def fn_resource_0_mjs_t2p_method_4346____398ba53a0f(state, local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, local_t2p_l1013_78f7c393d1_2, local_t2p_l1014_c613cca9a6_3):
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
    with state._heap.frame(state, (local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, local_t2p_l1013_78f7c393d1_2, local_t2p_l1014_c613cca9a6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1014_c613cca9a6_3.get()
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
                        value_21 = local_t2p_l1014_c613cca9a6_3.get()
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
                                    value_27 = local_t2p_l1014_c613cca9a6_3.get()
                                    local_t2p_l1015_0e45ce844a_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l1015_0e45ce844a_27)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1015_0e45ce844a_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = "close"
                                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_31,))
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_30, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    local_t2p_l1016_c31e294762_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l1016_c31e294762_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l1015_0e45ce844a_27
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = local_t2p_l1016_c31e294762_34
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_37, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    local_t2p_l1017_9476119c8e_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l1017_9476119c8e_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_42 = local_t2p_l1017_9476119c8e_40
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l1015_0e45ce844a_27
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l1016_c31e294762_34
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                with _roots.heap.scope_context:
                                    try:
                                        value_48 = _Vector([], 0)
                                        local_t2p_l1018_14cb2ba68c_48 = _roots.bind(_Cell(value_48))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_50 = _roots.keep(local_t2p_l1018_14cb2ba68c_48)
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
                                    value_55 = local_t2p_l1014_c613cca9a6_3.get()
                                    local_t2p_l1019_ac9ed1027f_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l1019_ac9ed1027f_55)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_57 = "disposal"
                                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_57,))
                                    local_t2p_l1020_1030a3f7bd_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l1020_1030a3f7bd_58)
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
                                                    local_t2p_l1021_4bcb4f8976_63 = value_63
                                                    _roots.scopes[-1].append(local_t2p_l1021_4bcb4f8976_63)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_65 = local_t2p_l1021_4bcb4f8976_63
                                                    value_66 = _Cell(value_65)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = "resolve"
                                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_67,))
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_66, value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    local_t2p_l1022_a0269abee9_70 = value_70
                                                    _roots.scopes[-1].append(local_t2p_l1022_a0269abee9_70)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_72 = local_t2p_l1021_4bcb4f8976_63
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = local_t2p_l1022_a0269abee9_70
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_73, value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    local_t2p_l1023_c295018892_76 = value_76
                                                    _roots.scopes[-1].append(local_t2p_l1023_c295018892_76)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_78 = local_t2p_l1023_c295018892_76
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = local_t2p_l1021_4bcb4f8976_63
                                                value_81 = _Cell(value_80)
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = local_t2p_l1022_a0269abee9_70
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_84 = _Vector([], 0)
                                                        local_t2p_l1024_b77f686448_84 = _roots.bind(_Cell(value_84))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_86 = _roots.keep(local_t2p_l1024_b77f686448_84)
                                                    value_87 = value_86
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_79, value_81, value_83, value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = value_89
                                            return value_90
                                        value_91 = _roots.keep(value_60())
                                        local_t2p_l1025_d9659c70bd_91 = value_91
                                        _roots.scopes[-1].append(local_t2p_l1025_d9659c70bd_91)
                                    _stmt_stack.append([])
                                    try:
                                        value_93 = local_t2p_l1019_ac9ed1027f_55
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l1020_1030a3f7bd_58
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l1025_d9659c70bd_91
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
                                    value_101 = local_t2p_l1025_d9659c70bd_91
                                    value_102 = value_101
                                value_103 = _roots.keep(value_102)
                    except _Thrown as value_26:
                        if value_26.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l1026_e9986fd524_103 = _roots.bind(_Cell(value_26.value))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_105 = local_t2p_l1014_c613cca9a6_3.get()
                                            local_t2p_l1027_13f322c0dc_105 = _roots.bind(_Cell(value_105))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_107 = "disposal"
                                            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_107,))
                                            local_t2p_l1028_479a90378c_108 = _roots.bind(_Cell(value_108))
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
                                                            local_t2p_l1029_2426763fb3_113 = value_113
                                                            _roots.scopes[-1].append(local_t2p_l1029_2426763fb3_113)
                                                        with _roots.heap.statement_context:
                                                            value_115 = local_t2p_l1029_2426763fb3_113
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = "reject"
                                                            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_117,))
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_116, value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            local_t2p_l1030_27ce635381_120 = value_120
                                                            _roots.scopes[-1].append(local_t2p_l1030_27ce635381_120)
                                                        with _roots.heap.statement_context:
                                                            value_122 = local_t2p_l1029_2426763fb3_113
                                                            value_123 = _Cell(value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = local_t2p_l1030_27ce635381_120
                                                            value_125 = _Cell(value_124)
                                                            _stmt_stack[-1].append(value_125)
                                                            value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_123, value_125)
                                                            _stmt_stack[-1].append(value_126)
                                                            local_t2p_l1031_6529ea265b_126 = value_126
                                                            _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_126)
                                                        value_128 = local_t2p_l1031_6529ea265b_126
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = local_t2p_l1029_2426763fb3_113
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = local_t2p_l1030_27ce635381_120
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_134 = local_t2p_l1012_d9641f60b9_1.get()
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
                                                                                local_t2p_l1032_ef2c76b35d_141 = value_141
                                                                                _roots.scopes[-1].append(local_t2p_l1032_ef2c76b35d_141)
                                                                            with _roots.heap.statement_context:
                                                                                value_143 = local_t2p_l1032_ef2c76b35d_141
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
                                                                                value_150 = local_t2p_l1032_ef2c76b35d_141
                                                                                value_151 = _Cell(value_150)
                                                                                _stmt_stack[-1].append(value_151)
                                                                                value_152 = _Cell("realmId")
                                                                                _stmt_stack[-1].append(value_152)
                                                                                value_153 = local_t2p_l1014_c613cca9a6_3.get()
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
                                                                                value_159 = local_t2p_l1032_ef2c76b35d_141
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
                                                                                        local_t2p_l1033_2226c52d3e_164 = value_164
                                                                                        _roots.scopes[-1].append(local_t2p_l1033_2226c52d3e_164)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_166 = local_t2p_l1033_2226c52d3e_164
                                                                                        value_167 = _Cell(value_166)
                                                                                        _stmt_stack[-1].append(value_167)
                                                                                        value_168 = "stringify"
                                                                                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_168,))
                                                                                        _stmt_stack[-1].append(value_169)
                                                                                        value_170 = _Cell(value_169)
                                                                                        _stmt_stack[-1].append(value_170)
                                                                                        value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_167, value_170)
                                                                                        _stmt_stack[-1].append(value_171)
                                                                                        local_t2p_l1034_89709077ed_171 = value_171
                                                                                        _roots.scopes[-1].append(local_t2p_l1034_89709077ed_171)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_173 = local_t2p_l1033_2226c52d3e_164
                                                                                        value_174 = _Cell(value_173)
                                                                                        _stmt_stack[-1].append(value_174)
                                                                                        value_175 = local_t2p_l1034_89709077ed_171
                                                                                        value_176 = _Cell(value_175)
                                                                                        _stmt_stack[-1].append(value_176)
                                                                                        value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_174, value_176)
                                                                                        _stmt_stack[-1].append(value_177)
                                                                                        local_t2p_l1035_96afe2a29e_177 = value_177
                                                                                        _roots.scopes[-1].append(local_t2p_l1035_96afe2a29e_177)
                                                                                    value_179 = local_t2p_l1035_96afe2a29e_177
                                                                                    value_180 = _Cell(value_179)
                                                                                    _stmt_stack[-1].append(value_180)
                                                                                    value_181 = local_t2p_l1033_2226c52d3e_164
                                                                                    value_182 = _Cell(value_181)
                                                                                    _stmt_stack[-1].append(value_182)
                                                                                    value_183 = local_t2p_l1034_89709077ed_171
                                                                                    value_184 = _Cell(value_183)
                                                                                    _stmt_stack[-1].append(value_184)
                                                                                    def value_185():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_186 = local_t2p_l1014_c613cca9a6_3.get()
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
                                                                                                local_t2p_l1036_fc230e2556_191 = _roots.bind(_Cell(value_191))
                                                                                            value_193 = _roots.keep(local_t2p_l1036_fc230e2556_191)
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
                                                                                value_207 = local_t2p_l1032_ef2c76b35d_141
                                                                                value_208 = _Cell(value_207)
                                                                                _stmt_stack[-1].append(value_208)
                                                                                value_209 = _Cell("cause")
                                                                                _stmt_stack[-1].append(value_209)
                                                                                value_210 = local_t2p_l1026_e9986fd524_103.get()
                                                                                _stmt_stack[-1].append(value_210)
                                                                                value_211 = _Cell(value_210)
                                                                                _stmt_stack[-1].append(value_211)
                                                                                value_212 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_208, value_209, value_211)
                                                                            value_213 = local_t2p_l1032_ef2c76b35d_141
                                                                            value_214 = value_213
                                                                        value_215 = _Cell(value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = _roots.keep(_Vector([value_215], 1))
                                                                        local_t2p_l1037_810c09e7d3_216 = _roots.bind(_Cell(value_216))
                                                                    value_218 = _roots.keep(local_t2p_l1037_810c09e7d3_216)
                                                                    value_219 = value_218
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_140, value_220)
                                                                _stmt_stack[-1].append(value_221)
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = _roots.keep(_Vector([value_222], 1))
                                                                local_t2p_l1038_e517f62b16_223 = _roots.bind(_Cell(value_223))
                                                            value_225 = _roots.keep(local_t2p_l1038_e517f62b16_223)
                                                            value_226 = value_225
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_129, value_131, value_133, value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = value_228
                                                    local_t2p_l1039_1785849b0e_229 = value_229
                                                    _roots.scopes[-1].append(local_t2p_l1039_1785849b0e_229)
                                                _stmt_stack.append([])
                                                try:
                                                    value_231 = local_t2p_l1027_13f322c0dc_105.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = local_t2p_l1028_479a90378c_108.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell(value_233)
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = local_t2p_l1039_1785849b0e_229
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
                                                value_239 = local_t2p_l1039_1785849b0e_229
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
                value_243 = local_t2p_l1014_c613cca9a6_3.get()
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
def fn_resource_0_mjs_t2p_construct_1987____92739d7177(state, local_t2p_l1169_09211bbcc4_0, local_t2p_l1170_35fe6f9258_1, local_t2p_l1171_ea6239606a_2, local_t2p_l1172_1d2f792765_3, local_t2p_l1173_1088a66643_4, local_t2p_l1174_300cd6e339_5):
    "Generated function: fn_resource_0_mjs_t2p_construct_1987____92739d7177"
    global _linked_fn_resource_0_mjs_t2p_construct_1987____92739d7177, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_construct_1987____92739d7177:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_construct_1987____92739d7177 = True
    with state._heap.frame(state, (local_t2p_l1169_09211bbcc4_0, local_t2p_l1170_35fe6f9258_1, local_t2p_l1171_ea6239606a_2, local_t2p_l1172_1d2f792765_3, local_t2p_l1173_1088a66643_4, local_t2p_l1174_300cd6e339_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1169_09211bbcc4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1170_35fe6f9258_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1171_ea6239606a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1172_1d2f792765_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1173_1088a66643_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1173_1088a66643_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1173_1088a66643_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(2.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1173_1088a66643_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(3.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1173_1088a66643_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(4.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1174_300cd6e339_5.get()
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
def fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06(state, local_t2p_l1175_28e549dce9_0, local_t2p_l1176_0132ea759c_1):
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
    with state._heap.frame(state, (local_t2p_l1175_28e549dce9_0, local_t2p_l1176_0132ea759c_1,)) as _roots:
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
                        local_t2p_l1177_430b8f22ad_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1177_430b8f22ad_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l1178_c094519707_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1178_c094519707_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("IFrameScriptRealm")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1177_430b8f22ad_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1175_28e549dce9_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1176_0132ea759c_1.get()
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
                        value_25 = local_t2p_l1178_c094519707_7
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_9, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1179_e093c216ba_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1179_e093c216ba_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1179_e093c216ba_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("prototype")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l1180_69ee3a64e9_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l1180_69ee3a64e9_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1180_69ee3a64e9_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("expose")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("expose")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(1.0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l1177_430b8f22ad_5
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1175_28e549dce9_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1176_0132ea759c_1.get()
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
                        value_57 = local_t2p_l1180_69ee3a64e9_32
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("execute")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("execute")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(1.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l1177_430b8f22ad_5
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l1175_28e549dce9_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l1176_0132ea759c_1.get()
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
                        value_80 = local_t2p_l1180_69ee3a64e9_32
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("dispose")
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("dispose")
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(0.0)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l1177_430b8f22ad_5
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l1175_28e549dce9_0.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l1176_0132ea759c_1.get()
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
                        value_103 = local_t2p_l1180_69ee3a64e9_32
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("close")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("close")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(0.0)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l1177_430b8f22ad_5
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l1175_28e549dce9_0.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l1176_0132ea759c_1.get()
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
                        value_126 = local_t2p_l1180_69ee3a64e9_32
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("assertLive")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("assertLive")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(2.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l1177_430b8f22ad_5
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l1175_28e549dce9_0.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l1176_0132ea759c_1.get()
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
                        value_149 = local_t2p_l1180_69ee3a64e9_32
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("executionError")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("executionError")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(2.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l1177_430b8f22ad_5
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l1175_28e549dce9_0.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l1176_0132ea759c_1.get()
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
                        value_172 = local_t2p_l1177_430b8f22ad_5
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l1179_e093c216ba_27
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
                    value_177 = local_t2p_l1179_e093c216ba_27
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

_linked_fn_resource_0_mjs_t2p_fn_6826____ea78a74b73 = False
def fn_resource_0_mjs_t2p_fn_6826____ea78a74b73(state, local_t2p_l1218_4fbac1cb27_0, local_t2p_l1219_c8cb06d6da_1, local_t2p_l1220_2a7be5cfb2_2, local_t2p_l1221_e72ebc42ad_3, local_t2p_l1222_94c6521933_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_6826____ea78a74b73"
    global _linked_fn_resource_0_mjs_t2p_fn_6826____ea78a74b73, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_6826____ea78a74b73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_6826____ea78a74b73 = True
    with state._heap.frame(state, (local_t2p_l1218_4fbac1cb27_0, local_t2p_l1219_c8cb06d6da_1, local_t2p_l1220_2a7be5cfb2_2, local_t2p_l1221_e72ebc42ad_3, local_t2p_l1222_94c6521933_4,)) as _roots:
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
                                value_6 = local_t2p_l1222_94c6521933_4.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = 0.0
                                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_8,))
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_7, value_10)
                                _stmt_stack[-1].append(value_11)
                                local_t2p_l1223_4ef665522d_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l1223_4ef665522d_11)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = local_t2p_l1223_4ef665522d_11
                            value_14 = value_13.tag
                            value_15 = value_14 == 0
                            value_16 = value_15
                            if not value_15:
                                value_17 = local_t2p_l1223_4ef665522d_11
                                value_18 = value_17.tag
                                value_19 = value_18 == 1
                                value_16 = value_19
                            if value_16:
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_21)
                                value_20 = value_21
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = local_t2p_l1223_4ef665522d_11
                                        local_t2p_l1224_64b0c2da61_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l1224_64b0c2da61_22)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = local_t2p_l1224_64b0c2da61_22
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = "toUpperCase"
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_25, value_28)
                                        _stmt_stack[-1].append(value_29)
                                        local_t2p_l1225_5f46dc2204_29 = value_29
                                        _roots.scopes[-1].append(local_t2p_l1225_5f46dc2204_29)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l1224_64b0c2da61_22
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l1225_5f46dc2204_29
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_32, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        local_t2p_l1226_e7e65226d2_35 = value_35
                                        _roots.scopes[-1].append(local_t2p_l1226_e7e65226d2_35)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = local_t2p_l1226_e7e65226d2_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l1224_64b0c2da61_22
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l1225_5f46dc2204_29
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_43 = _Vector([], 0)
                                            local_t2p_l1227_ef2c531b43_43 = _roots.bind(_Cell(value_43))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_45 = _roots.keep(local_t2p_l1227_ef2c531b43_43)
                                        value_46 = value_45
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_38, value_40, value_42, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = value_48
                                value_20 = value_49
                            value_50 = _roots.keep(value_20)
                        local_t2p_l1228_8a8582b8d4_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l1228_8a8582b8d4_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l1228_8a8582b8d4_50
                    value_53 = value_52.tag
                    value_54 = value_53 == 0
                    value_55 = value_54
                    if not value_54:
                        value_56 = local_t2p_l1228_8a8582b8d4_50
                        value_57 = value_56.tag
                        value_58 = value_57 == 1
                        value_55 = value_58
                    if value_55:
                        value_60 = ""
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_59 = value_61
                    else:
                        value_62 = local_t2p_l1228_8a8582b8d4_50
                        value_59 = value_62
                    value_63 = _roots.keep(value_59)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_64)
                value_66 = "use" + value_65
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l1222_94c6521933_4.get()
                        local_t2p_l1229_d26f282504_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l1229_d26f282504_67)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l1229_d26f282504_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "slice"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l1230_61b738fa33_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l1230_61b738fa33_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l1229_d26f282504_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l1230_61b738fa33_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l1231_ab187d4a51_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l1231_ab187d4a51_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l1231_ab187d4a51_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l1229_d26f282504_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l1230_61b738fa33_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = 1.0
                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                            value_90 = _Cell(value_89)
                            value_91 = _Vector([value_90], 1)
                            local_t2p_l1232_a20fc405fc_91 = _roots.bind(_Cell(value_91))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_93 = _roots.keep(local_t2p_l1232_a20fc405fc_91)
                        value_94 = value_93
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_83, value_85, value_87, value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = value_96
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_98)
                value_100 = value_99 + ""
                value_101 = "" + value_100
                value_102 = value_66 + value_101
                value_103 = value_102
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_103,))
                _stmt_stack[-1].append(value_104)
                _roots.operands[0].append(value_104)
                return value_104
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_105)
                return value_105
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_ctor_6947____69861a6021 = False
def fn_resource_0_mjs_t2p_ctor_6947____69861a6021(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2, local_t2p_l1272_9f2f24446b_3, local_t2p_l1273_f9a4ae6046_4):
    "Generated function: fn_resource_0_mjs_t2p_ctor_6947____69861a6021"
    global _linked_fn_resource_0_mjs_t2p_ctor_6947____69861a6021, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_ctor_6947____69861a6021:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_ctor_6947____69861a6021 = True
    with state._heap.frame(state, (local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2, local_t2p_l1272_9f2f24446b_3, local_t2p_l1273_f9a4ae6046_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1271_b9456dd8da_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1270_8ea8a6f395_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1272_9f2f24446b_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1269_3d3f5a42c0_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1273_f9a4ae6046_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_1eef7aab2f(state, value_7, value_9, value_11, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1270_8ea8a6f395_1.value = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l1270_8ea8a6f395_1.get()
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_construct_6992____c3d113b643 = False
def fn_resource_0_mjs_t2p_construct_6992____c3d113b643(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1292_b7f473c893_4):
    "Generated function: fn_resource_0_mjs_t2p_construct_6992____c3d113b643"
    global _linked_fn_resource_0_mjs_t2p_construct_6992____c3d113b643, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_construct_6992____c3d113b643:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_construct_6992____c3d113b643 = True
    with state._heap.frame(state, (local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1292_b7f473c893_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1288_bb17b16ab2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1290_1f4f246d68_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1289_4acf7b4858_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1291_6c83bfb5c3_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1292_b7f473c893_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_ctor_6992____49b438a1e5(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_resource_0_mjs_t2p_method_9898____1664d85e91 = False
def fn_resource_0_mjs_t2p_method_9898____1664d85e91(state, local_t2p_l1498_b2674d39a4_0, local_t2p_l1499_42784488eb_1, local_t2p_l1500_256fbf4309_2, local_t2p_l1501_29f929da22_3, local_t2p_l1502_4282b984c5_4):
    "Generated function: fn_resource_0_mjs_t2p_method_9898____1664d85e91"
    global _linked_fn_resource_0_mjs_t2p_method_9898____1664d85e91, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_9898____1664d85e91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_9898____1664d85e91 = True
    with state._heap.frame(state, (local_t2p_l1498_b2674d39a4_0, local_t2p_l1499_42784488eb_1, local_t2p_l1500_256fbf4309_2, local_t2p_l1501_29f929da22_3, local_t2p_l1502_4282b984c5_4,)) as _roots:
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
                                value_6 = local_t2p_l1501_29f929da22_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("factories")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l1503_c15165fe78_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l1503_c15165fe78_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l1503_c15165fe78_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l1504_5bcf5dec1c_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l1504_5bcf5dec1c_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l1503_c15165fe78_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1504_5bcf5dec1c_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l1505_d5ef840ef8_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l1505_d5ef840ef8_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l1505_d5ef840ef8_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1503_c15165fe78_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1504_5bcf5dec1c_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l1502_4282b984c5_4.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l1506_64be332e84_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l1506_64be332e84_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l1507_9728d5a870_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l1507_9728d5a870_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l1507_9728d5a870_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l1507_9728d5a870_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_47 = value_48
                    else:
                        value_49 = local_t2p_l1507_9728d5a870_38
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("definition")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_47 = value_52
                    value_53 = _roots.keep(value_47)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_10770____2756c18d5c = False
def fn_resource_0_mjs_t2p_call_10770____2756c18d5c(state, local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1, local_t2p_l1650_2056037574_2, local_t2p_l1651_c6cff4643a_3, local_t2p_l1652_9702237bc9_4, local_t2p_l1653_8a65f493a7_5):
    "Generated function: fn_resource_0_mjs_t2p_call_10770____2756c18d5c"
    global _linked_fn_resource_0_mjs_t2p_call_10770____2756c18d5c, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_10770____2756c18d5c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_10770____2756c18d5c = True
    with state._heap.frame(state, (local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1, local_t2p_l1650_2056037574_2, local_t2p_l1651_c6cff4643a_3, local_t2p_l1652_9702237bc9_4, local_t2p_l1653_8a65f493a7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1648_8c5590b543_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1649_35b3f8847f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1653_8a65f493a7_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1650_2056037574_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1653_8a65f493a7_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_10770____96778e70e9(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_16843____f1aa996c1e = False
def fn_resource_0_mjs_t2p_call_16843____f1aa996c1e(state, local_t2p_l2299_4284c996c6_0, local_t2p_l2300_4d77deacbf_1, local_t2p_l2301_c96c311476_2, local_t2p_l2302_1c26a75962_3, local_t2p_l2303_3138060387_4, local_t2p_l2304_d2981250c3_5):
    "Generated function: fn_resource_0_mjs_t2p_call_16843____f1aa996c1e"
    global _linked_fn_resource_0_mjs_t2p_call_16843____f1aa996c1e, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_16843____f1aa996c1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_16843____f1aa996c1e = True
    with state._heap.frame(state, (local_t2p_l2299_4284c996c6_0, local_t2p_l2300_4d77deacbf_1, local_t2p_l2301_c96c311476_2, local_t2p_l2302_1c26a75962_3, local_t2p_l2303_3138060387_4, local_t2p_l2304_d2981250c3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2299_4284c996c6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2300_4d77deacbf_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2304_d2981250c3_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2301_c96c311476_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2302_1c26a75962_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2304_d2981250c3_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_16843____a443c097e9(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_method_15172____c2fa5a87ab = False
def fn_resource_0_mjs_t2p_method_15172____c2fa5a87ab(state, local_t2p_l2321_3677a5889c_0, local_t2p_l2322_7ee6a8643f_1, local_t2p_l2323_73a0d0e405_2, local_t2p_l2324_3ca9a449fc_3, local_t2p_l2325_789cbcde28_4):
    "Generated function: fn_resource_0_mjs_t2p_method_15172____c2fa5a87ab"
    global _linked_fn_resource_0_mjs_t2p_method_15172____c2fa5a87ab, unit_0f7ae018257e, unit_3d0c4d3b503e, unit_48257737a064, unit_4c2ce7d21b60, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_method_15172____c2fa5a87ab:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_method_15172____c2fa5a87ab = True
    with state._heap.frame(state, (local_t2p_l2321_3677a5889c_0, local_t2p_l2322_7ee6a8643f_1, local_t2p_l2323_73a0d0e405_2, local_t2p_l2324_3ca9a449fc_3, local_t2p_l2325_789cbcde28_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2326_9b686c294e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2326_9b686c294e_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("buildFactory")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2327_98267f3242_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2327_98267f3242_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("slots")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2328_da0195a850_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2328_da0195a850_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("factories")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2329_8e6d2ee034_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2329_8e6d2ee034_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2326_9b686c294e_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("(name,seen)=>{const record=this.records.get(name);if(record?.spec===void 0||seen.has(name))return void 0;const branch=new Set(seen);branch.add(name);const active=new Set(this.entriesOfSlot(name));const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===name).flatMap(([child])=>{const node=buildSlot(child,branch);return node===void 0?[]:[node]});return{type:`slot`,name,kind:record.spec.kind,scope:record.spec.scope,...record.declaredBy===void 0?{}:{declaredBy:record.declaredBy},occupants:record.entries.map(entry=>({...entry.registrant===void 0?{}:{registrant:entry.registrant},...entry.options.key===void 0?{}:{key:entry.options.key},...entry.options.id===void 0?{}:{id:entry.options.id},...entry.options.order===void 0?{}:{order:entry.options.order},priority:entry.options.priority??0,active:active.has(entry)})),children}}")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2321_3677a5889c_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2324_3ca9a449fc_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l2326_9b686c294e_8
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_15203____a1258767a8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _storage._copy_1aae260824799b(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        return value_35(value_37, value_40, value_42)
                    return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_15203____a1258767a8, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_15203____a1258767a8), (state, capture0, capture1, capture2,))
                value_43 = _roots.keep(value_35(value_30, value_32, value_34))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_24, value_25, value_26, value_27, value_28, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l2327_98267f3242_12
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("buildFactory")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(1.0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("name=>{const definition=this.factories.get(name)?.definition;if(definition===void 0)return void 0;const nodeName=`factory:${name}`;const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===nodeName).flatMap(([child])=>{const node=buildSlot(child,new Set([nodeName]));return node===void 0?[]:[node]});return{type:`factory`,name,scope:definition.scope,...definition.registrant===void 0?{}:{registrant:definition.registrant},children}}")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l2321_3677a5889c_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l2324_3ca9a449fc_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l2326_9b686c294e_8
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_call_16104____686d393b90(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _storage._copy_1aae260824799b(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        return value_61(value_63, value_66, value_68)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_16104____686d393b90, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_16104____686d393b90), (state, capture0, capture1, capture2,))
                value_69 = _roots.keep(value_61(value_56, value_58, value_60))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_50, value_51, value_52, value_53, value_54, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l2325_789cbcde28_4.get()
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
                value_82 = not (value_81)
                value_83 = value_82
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_85)
                if value_86:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("node")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(False)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_87, value_88)
                            _stmt_stack[-1].append(value_89)
                            local_t2p_l2330_255b5c6196_89 = value_89
                            _roots.scopes[-1].append(local_t2p_l2330_255b5c6196_89)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_91 = local_t2p_l2330_255b5c6196_89
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            with _roots.heap.scope_context:
                                try:
                                    value_93 = local_t2p_l2325_789cbcde28_4.get()
                                    local_t2p_l2331_76127f7e43_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l2331_76127f7e43_93)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l2331_76127f7e43_93
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "startsWith"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l2332_e339670bfa_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l2332_e339670bfa_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l2331_76127f7e43_93
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l2332_e339670bfa_100
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_103, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    local_t2p_l2333_92c1e304d8_106 = value_106
                                    _roots.scopes[-1].append(local_t2p_l2333_92c1e304d8_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = local_t2p_l2333_92c1e304d8_106
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l2331_76127f7e43_93
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l2332_e339670bfa_100
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_114 = "factory:"
                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_114,))
                                        value_116 = _Cell(value_115)
                                        value_117 = _Vector([value_116], 1)
                                        local_t2p_l2334_7c5c646add_117 = _roots.bind(_Cell(value_117))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_119 = _roots.keep(local_t2p_l2334_7c5c646add_117)
                                    value_120 = value_119
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_109, value_111, value_113, value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = value_122
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_124)
                            if value_125:
                                value_127 = local_t2p_l2327_98267f3242_12
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_133():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_134 = local_t2p_l2325_789cbcde28_4.get()
                                                    local_t2p_l2335_208d976d6f_134 = value_134
                                                    _roots.scopes[-1].append(local_t2p_l2335_208d976d6f_134)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_136 = local_t2p_l2335_208d976d6f_134
                                                    value_137 = _Cell(value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = "slice"
                                                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_138,))
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_137, value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    local_t2p_l2336_749f3353a0_141 = value_141
                                                    _roots.scopes[-1].append(local_t2p_l2336_749f3353a0_141)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_143 = local_t2p_l2335_208d976d6f_134
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = local_t2p_l2336_749f3353a0_141
                                                    value_146 = _Cell(value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_144, value_146)
                                                    _stmt_stack[-1].append(value_147)
                                                    local_t2p_l2337_9ad04fbb3f_147 = value_147
                                                    _roots.scopes[-1].append(local_t2p_l2337_9ad04fbb3f_147)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_149 = local_t2p_l2337_9ad04fbb3f_147
                                                value_150 = _Cell(value_149)
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = local_t2p_l2335_208d976d6f_134
                                                value_152 = _Cell(value_151)
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = local_t2p_l2336_749f3353a0_141
                                                value_154 = _Cell(value_153)
                                                _stmt_stack[-1].append(value_154)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_155 = 8.0
                                                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_155,))
                                                        value_157 = _Cell(value_156)
                                                        value_158 = _Vector([value_157], 1)
                                                        local_t2p_l2338_8fc45c7d22_158 = _roots.bind(_Cell(value_158))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_160 = _roots.keep(local_t2p_l2338_8fc45c7d22_158)
                                                    value_161 = value_160
                                                value_162 = _Cell(value_161)
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_150, value_152, value_154, value_162)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = value_163
                                            return value_164
                                        value_165 = _roots.keep(value_133())
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _roots.keep(_Vector([value_166], 1))
                                        local_t2p_l2339_171167be62_167 = _roots.bind(_Cell(value_167))
                                    value_169 = _roots.keep(local_t2p_l2339_171167be62_167)
                                    value_170 = value_169
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("buildFactory")
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(True)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_130, value_132, value_171, value_172, value_173)
                                _stmt_stack[-1].append(value_174)
                                value_126 = value_174
                            else:
                                value_175 = local_t2p_l2326_9b686c294e_8
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l2325_789cbcde28_4.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = _Cell("Set")
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(True)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_183, value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        def value_187():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_188 = _Vector([], 0)
                                                    local_t2p_l2340_8fa05b7b78_188 = _roots.bind(_Cell(value_188))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_190 = _roots.keep(local_t2p_l2340_8fa05b7b78_188)
                                                value_191 = value_190
                                            return value_191
                                        value_192 = _roots.keep(value_187())
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_186, value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _roots.keep(_Vector([value_182, value_195], 2))
                                        local_t2p_l2341_083491e715_196 = _roots.bind(_Cell(value_196))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_198 = _roots.keep(local_t2p_l2341_083491e715_196)
                                    value_199 = value_198
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell("buildSlot")
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(True)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_178, value_180, value_200, value_201, value_202)
                                _stmt_stack[-1].append(value_203)
                                value_126 = value_203
                            value_204 = _Cell(value_126)
                            _stmt_stack[-1].append(value_204)
                            value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_92, value_204)
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l2330_255b5c6196_89
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            with _roots.heap.scope_context:
                                try:
                                    value_210 = 0.0
                                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_210,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_212)
                                value_213 = value_212
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_209, value_214)
                            value_216 = value_215
                            value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_216,))
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_218)
                            if value_219:
                                with _roots.heap.scope_context:
                                    try:
                                        value_221 = _Vector([], 0)
                                        local_t2p_l2342_2f737e7ace_221 = _roots.bind(_Cell(value_221))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_223 = _roots.keep(local_t2p_l2342_2f737e7ace_221)
                                    value_224 = value_223
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_225)
                                _stmt_stack[-1].append(value_226)
                                value_220 = value_226
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_227 = local_t2p_l2330_255b5c6196_89
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _roots.keep(_Vector([value_230], 1))
                                        local_t2p_l2343_dd5209a7e6_231 = _roots.bind(_Cell(value_231))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_233 = _roots.keep(local_t2p_l2343_dd5209a7e6_231)
                                    value_234 = value_233
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_235)
                                _stmt_stack[-1].append(value_236)
                                value_220 = value_236
                            _roots.operands[0].append(value_220)
                            return value_220
                        except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_237 = local_t2p_l2328_da0195a850_16
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_239 = _Vector([], 0)
                                        local_t2p_l2344_70d877a1d5_239 = _roots.bind(_Cell(value_239))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_241 = _roots.keep(local_t2p_l2344_70d877a1d5_239)
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        def value_243():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_244 = local_t2p_l2324_3ca9a449fc_3.get()
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _Cell("records")
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_245, value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    local_t2p_l2345_cd29fafb41_247 = value_247
                                                    _roots.scopes[-1].append(local_t2p_l2345_cd29fafb41_247)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_249 = local_t2p_l2345_cd29fafb41_247
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = "entries"
                                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_251,))
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_250, value_253)
                                                    _stmt_stack[-1].append(value_254)
                                                    local_t2p_l2346_a1a331084c_254 = value_254
                                                    _roots.scopes[-1].append(local_t2p_l2346_a1a331084c_254)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_256 = local_t2p_l2345_cd29fafb41_247
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = local_t2p_l2346_a1a331084c_254
                                                    value_259 = _Cell(value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_257, value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    local_t2p_l2347_7bbaf5969e_260 = value_260
                                                    _roots.scopes[-1].append(local_t2p_l2347_7bbaf5969e_260)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_262 = local_t2p_l2347_7bbaf5969e_260
                                                value_263 = _Cell(value_262)
                                                _stmt_stack[-1].append(value_263)
                                                value_264 = local_t2p_l2345_cd29fafb41_247
                                                value_265 = _Cell(value_264)
                                                _stmt_stack[-1].append(value_265)
                                                value_266 = local_t2p_l2346_a1a331084c_254
                                                value_267 = _Cell(value_266)
                                                _stmt_stack[-1].append(value_267)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_268 = _Vector([], 0)
                                                        local_t2p_l2348_bc727b0b5f_268 = _roots.bind(_Cell(value_268))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_270 = _roots.keep(local_t2p_l2348_bc727b0b5f_268)
                                                    value_271 = value_270
                                                value_272 = _Cell(value_271)
                                                _stmt_stack[-1].append(value_272)
                                                value_273 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_263, value_265, value_267, value_272)
                                                _stmt_stack[-1].append(value_273)
                                                value_274 = value_273
                                            return value_274
                                        value_275 = _roots.keep(value_243())
                                        value_276 = _Cell(value_275)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_242, value_276)
                                    value_278 = _roots.keep(local_t2p_l2344_70d877a1d5_239)
                                    value_279 = value_278
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_280)
                                _stmt_stack[-1].append(value_281)
                                local_t2p_l2349_f13839ddf0_281 = value_281
                                _roots.scopes[-1].append(local_t2p_l2349_f13839ddf0_281)
                            _stmt_stack.append([])
                            try:
                                value_283 = local_t2p_l2349_f13839ddf0_281
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = "filter"
                                value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_285,))
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_284, value_287)
                                _stmt_stack[-1].append(value_288)
                                local_t2p_l2350_da6fda5d85_288 = value_288
                                _roots.scopes[-1].append(local_t2p_l2350_da6fda5d85_288)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_290 = local_t2p_l2349_f13839ddf0_281
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = local_t2p_l2350_da6fda5d85_288
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_291, value_293)
                                _stmt_stack[-1].append(value_294)
                                local_t2p_l2351_6554d40a5d_294 = value_294
                                _roots.scopes[-1].append(local_t2p_l2351_6554d40a5d_294)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_296 = local_t2p_l2351_6554d40a5d_294
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = local_t2p_l2349_f13839ddf0_281
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = local_t2p_l2350_da6fda5d85_288
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_302 = _Cell("")
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell("([,record])=>record.spec!==void 0&&record.parent===void 0")
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(False)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _Cell(True)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = local_t2p_l2321_3677a5889c_0.get()
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    def value_309(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_16776____baf6f45f94(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_310 = capture0.get()
                                            value_311 = _Cell(value_310)
                                            return value_309(value_311)
                                        return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_16776____baf6f45f94, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_16776____baf6f45f94), (state, capture0,))
                                    value_312 = _roots.keep(value_309(value_308))
                                    value_313 = _Cell(value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_302, value_303, value_304, value_305, value_306, value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell(value_314)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = _roots.keep(_Vector([value_315], 1))
                                    local_t2p_l2352_17d3714f0e_316 = _roots.bind(_Cell(value_316))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_318 = _roots.keep(local_t2p_l2352_17d3714f0e_316)
                                value_319 = value_318
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_297, value_299, value_301, value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = value_321
                        local_t2p_l2353_543e622721_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l2353_543e622721_322)
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l2353_543e622721_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = "flatMap"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_325, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l2354_660a0812e7_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l2354_660a0812e7_329)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_331 = local_t2p_l2353_543e622721_322
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l2354_660a0812e7_329
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_332, value_334)
                        _stmt_stack[-1].append(value_335)
                        local_t2p_l2355_3bb19a01d8_335 = value_335
                        _roots.scopes[-1].append(local_t2p_l2355_3bb19a01d8_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_337 = local_t2p_l2355_3bb19a01d8_335
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l2353_543e622721_322
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l2354_660a0812e7_329
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_343 = _Cell("")
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(1.0)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell("([name])=>{const node=buildSlot(name,new Set);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_345)
                            value_346 = _Cell(False)
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(True)
                            _stmt_stack[-1].append(value_347)
                            value_348 = local_t2p_l2321_3677a5889c_0.get()
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l2326_9b686c294e_8
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            def value_352(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_resource_0_mjs_t2p_call_16843____f1aa996c1e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_353 = capture0.get()
                                    value_354 = _Cell(value_353)
                                    value_355 = capture1.get()
                                    value_356 = _Cell(value_355)
                                    return value_352(value_354, value_356)
                                return _Function(fn_resource_0_mjs_t2p_call_16843____f1aa996c1e, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_16843____f1aa996c1e), (state, capture0, capture1,))
                            value_357 = _roots.keep(value_352(value_349, value_351))
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_343, value_344, value_345, value_346, value_347, value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = _roots.keep(_Vector([value_360], 1))
                            local_t2p_l2356_53befdf30a_361 = _roots.bind(_Cell(value_361))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_363 = _roots.keep(local_t2p_l2356_53befdf30a_361)
                        value_364 = value_363
                    value_365 = _Cell(value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_338, value_340, value_342, value_365)
                    _stmt_stack[-1].append(value_366)
                    value_367 = value_366
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_238, value_368)
            _stmt_stack.append([])
            try:
                value_370 = local_t2p_l2329_8e6d2ee034_20
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_372 = _Vector([], 0)
                                local_t2p_l2357_9b19cb3a78_372 = _roots.bind(_Cell(value_372))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_374 = _roots.keep(local_t2p_l2357_9b19cb3a78_372)
                                value_375 = _Cell(value_374)
                                _stmt_stack[-1].append(value_375)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_376 = local_t2p_l2324_3ca9a449fc_3.get()
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = _Cell(value_376)
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = _Cell("factories")
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_377, value_378)
                                        _stmt_stack[-1].append(value_379)
                                        local_t2p_l2358_8bcb59057d_379 = value_379
                                        _roots.scopes[-1].append(local_t2p_l2358_8bcb59057d_379)
                                    with _roots.heap.statement_context:
                                        value_381 = local_t2p_l2358_8bcb59057d_379
                                        value_382 = _Cell(value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = "keys"
                                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_383,))
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_382, value_385)
                                        _stmt_stack[-1].append(value_386)
                                        local_t2p_l2359_55f99c0315_386 = value_386
                                        _roots.scopes[-1].append(local_t2p_l2359_55f99c0315_386)
                                    with _roots.heap.statement_context:
                                        value_388 = local_t2p_l2358_8bcb59057d_379
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = local_t2p_l2359_55f99c0315_386
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_389, value_391)
                                        _stmt_stack[-1].append(value_392)
                                        local_t2p_l2360_42eff40e7e_392 = value_392
                                        _roots.scopes[-1].append(local_t2p_l2360_42eff40e7e_392)
                                    value_394 = local_t2p_l2360_42eff40e7e_392
                                    value_395 = _Cell(value_394)
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = local_t2p_l2358_8bcb59057d_379
                                    value_397 = _Cell(value_396)
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = local_t2p_l2359_55f99c0315_386
                                    value_399 = _Cell(value_398)
                                    _stmt_stack[-1].append(value_399)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_400 = _Vector([], 0)
                                            local_t2p_l2361_adc6937367_400 = _roots.bind(_Cell(value_400))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_402 = _roots.keep(local_t2p_l2361_adc6937367_400)
                                        value_403 = value_402
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_395, value_397, value_399, value_404)
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = value_405
                                value_407 = _Cell(value_406)
                                _stmt_stack[-1].append(value_407)
                                value_408 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_375, value_407)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_409 = _roots.keep(local_t2p_l2357_9b19cb3a78_372)
                            value_410 = value_409
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_411)
                        _stmt_stack[-1].append(value_412)
                        local_t2p_l2362_8e80d3f276_412 = value_412
                        _roots.scopes[-1].append(local_t2p_l2362_8e80d3f276_412)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_414 = local_t2p_l2362_8e80d3f276_412
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = "flatMap"
                        value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_416,))
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_415, value_418)
                        _stmt_stack[-1].append(value_419)
                        local_t2p_l2363_50fd08e87d_419 = value_419
                        _roots.scopes[-1].append(local_t2p_l2363_50fd08e87d_419)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_421 = local_t2p_l2362_8e80d3f276_412
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = local_t2p_l2363_50fd08e87d_419
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_422, value_424)
                        _stmt_stack[-1].append(value_425)
                        local_t2p_l2364_b0aa43fb22_425 = value_425
                        _roots.scopes[-1].append(local_t2p_l2364_b0aa43fb22_425)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_427 = local_t2p_l2364_b0aa43fb22_425
                    value_428 = _Cell(value_427)
                    _stmt_stack[-1].append(value_428)
                    value_429 = local_t2p_l2362_8e80d3f276_412
                    value_430 = _Cell(value_429)
                    _stmt_stack[-1].append(value_430)
                    value_431 = local_t2p_l2363_50fd08e87d_419
                    value_432 = _Cell(value_431)
                    _stmt_stack[-1].append(value_432)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_433 = _Cell("")
                            _stmt_stack[-1].append(value_433)
                            value_434 = _Cell(1.0)
                            _stmt_stack[-1].append(value_434)
                            value_435 = _Cell("name=>{const node=buildFactory(name);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_435)
                            value_436 = _Cell(False)
                            _stmt_stack[-1].append(value_436)
                            value_437 = _Cell(True)
                            _stmt_stack[-1].append(value_437)
                            value_438 = local_t2p_l2321_3677a5889c_0.get()
                            _stmt_stack[-1].append(value_438)
                            value_439 = _Cell(value_438)
                            _stmt_stack[-1].append(value_439)
                            value_440 = local_t2p_l2327_98267f3242_12
                            value_441 = _Cell(value_440)
                            _stmt_stack[-1].append(value_441)
                            def value_442(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_443 = capture0.get()
                                    value_444 = _Cell(value_443)
                                    value_445 = capture1.get()
                                    value_446 = _Cell(value_445)
                                    return value_442(value_444, value_446)
                                return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7), (state, capture0, capture1,))
                            value_447 = _roots.keep(value_442(value_439, value_441))
                            value_448 = _Cell(value_447)
                            _stmt_stack[-1].append(value_448)
                            value_449 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_433, value_434, value_435, value_436, value_437, value_448)
                            _stmt_stack[-1].append(value_449)
                            value_450 = _Cell(value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = _roots.keep(_Vector([value_450], 1))
                            local_t2p_l2365_28709fb8c6_451 = _roots.bind(_Cell(value_451))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_453 = _roots.keep(local_t2p_l2365_28709fb8c6_451)
                        value_454 = value_453
                    value_455 = _Cell(value_454)
                    _stmt_stack[-1].append(value_455)
                    value_456 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_428, value_430, value_432, value_455)
                    _stmt_stack[-1].append(value_456)
                    value_457 = value_456
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_371, value_458)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_460 = _Vector([], 0)
                        local_t2p_l2366_fa80a698da_460 = _roots.bind(_Cell(value_460))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_462 = _roots.keep(local_t2p_l2366_fa80a698da_460)
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = local_t2p_l2328_da0195a850_16
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_463, value_467)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_469 = _roots.keep(local_t2p_l2366_fa80a698da_460)
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = local_t2p_l2329_8e6d2ee034_20
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        value_473 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_470, value_474)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_476 = _roots.keep(local_t2p_l2366_fa80a698da_460)
                    value_477 = value_476
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_478)
                _stmt_stack[-1].append(value_479)
                _roots.operands[0].append(value_479)
                return value_479
            except (_Return, _Thrown) as _stmt_error:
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
                value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_480)
                return value_480
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7 = False
def fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7(state, local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3, local_t2p_l2508_dd3d0ef52f_4):
    "Generated function: fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7"
    global _linked_fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7 = True
    with state._heap.frame(state, (local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3, local_t2p_l2508_dd3d0ef52f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2504_d6031db121_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2505_1c3aa28386_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2506_34ed1a4d15_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2507_bb95c5d350_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2508_dd3d0ef52f_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_48257737a064.fn_resource_0_mjs_t2p_method_17443____1eeaf771c6(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_17811____27c53ab9bd = False
def fn_resource_0_mjs_t2p_method_17811____27c53ab9bd(state, local_t2p_l2547_3033cc2a87_0, local_t2p_l2548_f7114f6555_1, local_t2p_l2549_8e839331d5_2, local_t2p_l2550_631005aba6_3, local_t2p_l2551_8c75d7a2aa_4, local_t2p_l2552_532de5ce98_5, local_t2p_l2553_eb9a87f8f5_6):
    "Generated function: fn_resource_0_mjs_t2p_method_17811____27c53ab9bd"
    global _linked_fn_resource_0_mjs_t2p_method_17811____27c53ab9bd, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_17811____27c53ab9bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_17811____27c53ab9bd = True
    with state._heap.frame(state, (local_t2p_l2547_3033cc2a87_0, local_t2p_l2548_f7114f6555_1, local_t2p_l2549_8e839331d5_2, local_t2p_l2550_631005aba6_3, local_t2p_l2551_8c75d7a2aa_4, local_t2p_l2552_532de5ce98_5, local_t2p_l2553_eb9a87f8f5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l2554_6908a723ec_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_10 = _roots.keep(local_t2p_l2554_6908a723ec_8)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = local_t2p_l2550_631005aba6_3.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell("entryErrorListeners")
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_11, value_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l2554_6908a723ec_8)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2555_01ba3e12d7_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2555_01ba3e12d7_23.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(0.0)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_26, value_27)
                        local_t2p_l2556_2afbeb431a_28 = value_28
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_32 = local_t2p_l2556_2afbeb431a_28
                                            value_33 = value_32 >= 0.0
                                            value_34 = value_33
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_34:
                                            break
                                        try:
                                            def value_35():
                                                nonlocal local_t2p_l2556_2afbeb431a_28
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_36 = local_t2p_l2555_01ba3e12d7_23.get()
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = local_t2p_l2556_2afbeb431a_28
                                                        value_39 = _Cell(value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_37, value_39)
                                                        _stmt_stack[-1].append(value_40)
                                                        local_t2p_l2557_445ce459ce_40 = value_40
                                                        _roots.scopes[-1].append(local_t2p_l2557_445ce459ce_40)
                                                    with _roots.heap.statement_context:
                                                        value_42 = local_t2p_l2557_445ce459ce_40
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = _Cell(value_44)
                                                        _stmt_stack[-1].append(value_45)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_46 = local_t2p_l2551_8c75d7a2aa_4.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = _Cell(value_46)
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_47)
                                                                value_49 = value_48 + ""
                                                                value_50 = "factory:" + value_49
                                                                value_51 = value_50
                                                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_51,))
                                                                _stmt_stack[-1].append(value_52)
                                                                value_53 = _Cell(value_52)
                                                                _stmt_stack[-1].append(value_53)
                                                                value_54 = local_t2p_l2552_532de5ce98_5.get()
                                                                _stmt_stack[-1].append(value_54)
                                                                value_55 = _Cell(value_54)
                                                                _stmt_stack[-1].append(value_55)
                                                                value_56 = local_t2p_l2553_eb9a87f8f5_6.get()
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                        _stmt_stack[-1].append(value_58)
                                                                        local_t2p_l2558_a8d147778b_58 = value_58
                                                                        _roots.scopes[-1].append(local_t2p_l2558_a8d147778b_58)
                                                                    with _roots.heap.statement_context:
                                                                        value_60 = local_t2p_l2558_a8d147778b_58
                                                                        value_61 = _Cell(value_60)
                                                                        _stmt_stack[-1].append(value_61)
                                                                        value_62 = _Cell("abdicated")
                                                                        _stmt_stack[-1].append(value_62)
                                                                        value_63 = False
                                                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_63,))
                                                                        _stmt_stack[-1].append(value_64)
                                                                        value_65 = _Cell(value_64)
                                                                        _stmt_stack[-1].append(value_65)
                                                                        value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_61, value_62, value_65)
                                                                    value_67 = local_t2p_l2558_a8d147778b_58
                                                                    value_68 = value_67
                                                                value_69 = _Cell(value_68)
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = _roots.keep(_Vector([value_53, value_55, value_57, value_69], 4))
                                                                local_t2p_l2559_02f5992d46_70 = _roots.bind(_Cell(value_70))
                                                            value_72 = _roots.keep(local_t2p_l2559_02f5992d46_70)
                                                            value_73 = value_72
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(True)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_43, value_45, value_74, value_75, value_76)
                                                        _stmt_stack[-1].append(value_77)
                                            value_35()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_78():
                                                nonlocal local_t2p_l2556_2afbeb431a_28
                                                _stmt_stack.append([])
                                                try:
                                                    value_79 = local_t2p_l2555_01ba3e12d7_23.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = local_t2p_l2556_2afbeb431a_28
                                                    value_82 = value_81 + 1.0
                                                    value_83 = _Cell(value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_80, value_83)
                                                    local_t2p_l2556_2afbeb431a_28 = value_84
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_78()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_31:
                                if value_31.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2560_5c25be2b10_84 = _roots.bind(_Cell(value_31.value))
                                        with _roots.heap.statement_context:
                                            value_86 = None
                                            try:
                                                try:
                                                    def value_88():
                                                        nonlocal local_t2p_l2556_2afbeb431a_28
                                                        with _roots.heap.statement_context:
                                                            value_89 = local_t2p_l2555_01ba3e12d7_23.get()
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = _Cell(value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_90)
                                                    value_88()
                                                except _Thrown as value_87:
                                                    if value_87.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2561_a57989ca00_91 = _roots.bind(_Cell(value_87.value))
                                                    else:
                                                        raise
                                            except BaseException as value_87:
                                                value_86 = value_87
                                            if not isinstance(value_86, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_86):
                                                        pass
                                                except BaseException as value_87:
                                                    value_86 = value_87
                                            if value_86 is not None:
                                                raise value_86
                                        _stmt_stack.append([])
                                        try:
                                            value_93 = local_t2p_l2560_5c25be2b10_84.get()
                                            _stmt_stack[-1].append(value_93)
                                            raise _Thrown("_exception_1aae260824799b", value_93, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_31:
                            value_30 = value_31
                        if not isinstance(value_30, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_30):
                                    _stmt_stack.append([])
                                    try:
                                        value_94 = local_t2p_l2555_01ba3e12d7_23.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_95)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_31:
                                value_30 = value_31
                        if value_30 is not None:
                            raise value_30
            _stmt_stack.append([])
            try:
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_97)
                raise _Return(value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_18726____900f33e99a = False
def fn_resource_0_mjs_t2p_call_18726____900f33e99a(state, local_t2p_l2703_35e1611b86_0, local_t2p_l2704_e3d5486f4a_1, local_t2p_l2705_9b2d67f8e4_2, local_t2p_l2706_55f5b296e8_3, local_t2p_l2707_133509a3b6_4):
    "Generated function: fn_resource_0_mjs_t2p_call_18726____900f33e99a"
    global _linked_fn_resource_0_mjs_t2p_call_18726____900f33e99a, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_18726____900f33e99a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_18726____900f33e99a = True
    with state._heap.frame(state, (local_t2p_l2703_35e1611b86_0, local_t2p_l2704_e3d5486f4a_1, local_t2p_l2705_9b2d67f8e4_2, local_t2p_l2706_55f5b296e8_3, local_t2p_l2707_133509a3b6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2703_35e1611b86_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2704_e3d5486f4a_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2705_9b2d67f8e4_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2706_55f5b296e8_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2707_133509a3b6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_36522bb3f655.fn_resource_0_mjs_t2p_method_18726____b5e14bd996(state, value_7, value_9, value_11, value_13, value_18)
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
