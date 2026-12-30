# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a = True
    with state._heap.frame(state, (local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l61_2f58a2b6a6_4.get()
                        local_t2p_l62_b3013a9588_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "lastIndex"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l63_db453540ac_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_11 = 0.0
                            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
                            local_t2p_l64_adcd6ff785_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l62_b3013a9588_6
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l63_db453540ac_9
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l64_adcd6ff785_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l64_adcd6ff785_12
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
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l61_2f58a2b6a6_4.get()
                        local_t2p_l65_f9c133897b_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l65_f9c133897b_25
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "test"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l66_5e235f308e_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l65_f9c133897b_25
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l66_5e235f308e_32
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l67_c324e1f797_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l67_c324e1f797_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l65_f9c133897b_25
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l66_5e235f308e_32
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l60_9f8a8b22eb_3.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("hostname")
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _roots.keep(_Vector([value_50], 1))
                            local_t2p_l68_7c1e8a52bd_51 = _roots.bind(_Cell(value_51))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_53 = _roots.keep(local_t2p_l68_7c1e8a52bd_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_00d0b4070b = False
def fn____npm_cache_packages_e149b34141797f1bdf_00d0b4070b(state, local_t2p_l911_219720eed0_0, local_t2p_l912_0f23a44815_1, local_t2p_l913_fad8ad5d81_2, local_t2p_l914_cc39e8f058_3, local_t2p_l915_8f4ac80bf9_4, local_t2p_l916_39a91f0ae6_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00d0b4070b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_00d0b4070b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_571c9e1ba29a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_00d0b4070b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_00d0b4070b = True
    with state._heap.frame(state, (local_t2p_l911_219720eed0_0, local_t2p_l912_0f23a44815_1, local_t2p_l913_fad8ad5d81_2, local_t2p_l914_cc39e8f058_3, local_t2p_l915_8f4ac80bf9_4, local_t2p_l916_39a91f0ae6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l914_cc39e8f058_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("issues")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l917_2f1829726b_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l917_2f1829726b_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l917_2f1829726b_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "some"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l918_0317907e44_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l918_0317907e44_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l917_2f1829726b_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l918_0317907e44_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l919_656cf0cafa_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l919_656cf0cafa_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l919_656cf0cafa_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l917_2f1829726b_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l918_0317907e44_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = _Cell("")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(1.0)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("(iss) => iss.code !== \"unrecognized_keys\"")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(False)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(True)
                            _stmt_stack[-1].append(value_35)
                            def value_36():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_5161889578(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_36()
                                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_5161889578, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_5161889578), (state, ))
                            value_37 = _roots.keep(value_36())
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_31, value_32, value_33, value_34, value_35, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l920_69fd72e8f7_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l920_69fd72e8f7_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                if value_49:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_50 = local_t2p_l914_cc39e8f058_3.get()
                                local_t2p_l921_7b8cf40a5a_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l921_7b8cf40a5a_50)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_52 = "aborted"
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                local_t2p_l922_ec6882db8b_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l922_ec6882db8b_53)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_55 = True
                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                                    local_t2p_l923_8eaca52f49_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l923_8eaca52f49_56)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l921_7b8cf40a5a_50
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l922_ec6882db8b_53
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l923_8eaca52f49_56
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
                                value_66 = local_t2p_l923_8eaca52f49_56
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
                    try:
                        value_69 = local_t2p_l914_cc39e8f058_3.get()
                        _roots.operands[0].append(value_69)
                        return value_69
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
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l915_8f4ac80bf9_4.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("_zod")
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l924_90476d8159_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l924_90476d8159_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l924_90476d8159_73
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = "run"
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_76, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l925_62f5dd8f2e_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l924_90476d8159_73
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l925_62f5dd8f2e_80
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_83, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l926_b296909323_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l926_b296909323_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = local_t2p_l926_b296909323_86
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = local_t2p_l924_90476d8159_73
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = local_t2p_l925_62f5dd8f2e_80
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l927_7bd715d3ff_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l927_7bd715d3ff_94)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l927_7bd715d3ff_94
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("value")
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l914_cc39e8f058_3.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("value")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_97, value_98, value_103)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l927_7bd715d3ff_94
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("issues")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l914_cc39e8f058_3.get()
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell("issues")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_106, value_107, value_112)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_114 = local_t2p_l927_7bd715d3ff_94
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l916_39a91f0ae6_5.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _roots.keep(_Vector([value_116, value_118], 2))
                            local_t2p_l928_9ea648a8e3_119 = _roots.bind(_Cell(value_119))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_121 = _roots.keep(local_t2p_l928_9ea648a8e3_119)
                        value_122 = value_121
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_89, value_91, value_93, value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = value_124
                _roots.operands[0].append(value_125)
                return value_125
            except (_Return, _Thrown) as _stmt_error:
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
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_126)
                return value_126
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6fad971117 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6fad971117(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6fad971117"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fad971117, unit_0cc707b6e6a3, unit_15117e683c2d, unit_2128f912f635, unit_267b7e6535c3, unit_31bab27ef392, unit_3d8dc11f01f2, unit_4232b63ffcb1, unit_571c9e1ba29a, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_af5bb352bec5, unit_b2f09dbb9d56, unit_cf4162918c00, unit_d2a563a02b60, unit_ed7ded5195a6, unit_f22fe843b75e, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fad971117:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fad971117 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodType")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("$ZodType_284")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3(state)
                    def clone():
                        return value_5()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("standardProps")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("standardProps_5743")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_373b5522a8(state)
                    def clone():
                        return value_14()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_373b5522a8, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_373b5522a8), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("clone")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("clone")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("./util.js")
                _stmt_stack[-1].append(value_21)
                def value_22():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c(state)
                    def clone():
                        return value_22()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_19, value_20, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("$ZodString")
                _stmt_stack[-1].append(value_27)
                value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("$ZodString_6335")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9989787468(state)
                    def clone():
                        return value_31()
                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9989787468, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9989787468), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_27, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("$ZodStringFormat")
                _stmt_stack[-1].append(value_36)
                value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("$ZodStringFormat_7061")
                _stmt_stack[-1].append(value_39)
                def value_40():
                    def invoke():
                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff(state)
                    def clone():
                        return value_40()
                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff), (state, ))
                value_41 = _roots.keep(value_40())
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_36, value_38, value_39, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("$ZodGUID")
                _stmt_stack[-1].append(value_45)
                value_46 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("$ZodGUID_7292")
                _stmt_stack[-1].append(value_48)
                def value_49():
                    def invoke():
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de(state)
                    def clone():
                        return value_49()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de), (state, ))
                value_50 = _roots.keep(value_49())
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_45, value_47, value_48, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("$ZodUUID")
                _stmt_stack[-1].append(value_54)
                value_55 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("$ZodUUID_7468")
                _stmt_stack[-1].append(value_57)
                def value_58():
                    def invoke():
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_421fba82ee(state)
                    def clone():
                        return value_58()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_421fba82ee, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_421fba82ee), (state, ))
                value_59 = _roots.keep(value_58())
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_54, value_56, value_57, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("$ZodEmail")
                _stmt_stack[-1].append(value_63)
                value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("$ZodEmail_8079")
                _stmt_stack[-1].append(value_66)
                def value_67():
                    def invoke():
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d(state)
                    def clone():
                        return value_67()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d), (state, ))
                value_68 = _roots.keep(value_67())
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_63, value_65, value_66, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("URL_BAD_FORMAT")
                _stmt_stack[-1].append(value_72)
                value_73 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("URL_BAD_FORMAT_8335")
                _stmt_stack[-1].append(value_75)
                def value_76():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0(state)
                    def clone():
                        return value_76()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0), (state, ))
                value_77 = _roots.keep(value_76())
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_72, value_74, value_75, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("URL_UNPARSEABLE")
                _stmt_stack[-1].append(value_81)
                value_82 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("URL_UNPARSEABLE_8410")
                _stmt_stack[-1].append(value_84)
                def value_85():
                    def invoke():
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_a98e2aef01(state)
                    def clone():
                        return value_85()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_a98e2aef01, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_a98e2aef01), (state, ))
                value_86 = _roots.keep(value_85())
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_81, value_83, value_84, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("canParseURL")
                _stmt_stack[-1].append(value_90)
                value_91 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("canParseURL_8447")
                _stmt_stack[-1].append(value_93)
                def value_94():
                    def invoke():
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_bbf4bd4ceb(state)
                    def clone():
                        return value_94()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_bbf4bd4ceb, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_bbf4bd4ceb), (state, ))
                value_95 = _roots.keep(value_94())
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_90, value_92, value_93, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("validateURL")
                _stmt_stack[-1].append(value_99)
                value_100 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("validateURL_8705")
                _stmt_stack[-1].append(value_102)
                def value_103():
                    def invoke():
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_9cc7e9ee2e(state)
                    def clone():
                        return value_103()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_9cc7e9ee2e, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_9cc7e9ee2e), (state, ))
                value_104 = _roots.keep(value_103())
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_99, value_101, value_102, value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("parseURLObject")
                _stmt_stack[-1].append(value_108)
                value_109 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("parseURLObject_9004")
                _stmt_stack[-1].append(value_111)
                def value_112():
                    def invoke():
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_70595f2551(state)
                    def clone():
                        return value_112()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_70595f2551, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_70595f2551), (state, ))
                value_113 = _roots.keep(value_112())
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_108, value_110, value_111, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("stripTabAndNewline")
                _stmt_stack[-1].append(value_117)
                value_118 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("stripTabAndNewline_10066")
                _stmt_stack[-1].append(value_120)
                def value_121():
                    def invoke():
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_7bf2da86d8(state)
                    def clone():
                        return value_121()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_7bf2da86d8, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_7bf2da86d8), (state, ))
                value_122 = _roots.keep(value_121())
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_117, value_119, value_120, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell("urlHostnameOk")
                _stmt_stack[-1].append(value_126)
                value_127 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("urlHostnameOk_10161")
                _stmt_stack[-1].append(value_129)
                def value_130():
                    def invoke():
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_b5d4c0f7fe(state)
                    def clone():
                        return value_130()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_b5d4c0f7fe, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_b5d4c0f7fe), (state, ))
                value_131 = _roots.keep(value_130())
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_126, value_128, value_129, value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("urlProtocolOk")
                _stmt_stack[-1].append(value_135)
                value_136 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("urlProtocolOk_10278")
                _stmt_stack[-1].append(value_138)
                def value_139():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f(state)
                    def clone():
                        return value_139()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f), (state, ))
                value_140 = _roots.keep(value_139())
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_135, value_137, value_138, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("$ZodURL")
                _stmt_stack[-1].append(value_144)
                value_145 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("$ZodURL_10449")
                _stmt_stack[-1].append(value_147)
                def value_148():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e(state)
                    def clone():
                        return value_148()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e), (state, ))
                value_149 = _roots.keep(value_148())
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_144, value_146, value_147, value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("$ZodEmoji")
                _stmt_stack[-1].append(value_153)
                value_154 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("$ZodEmoji_12884")
                _stmt_stack[-1].append(value_156)
                def value_157():
                    def invoke():
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_4aad3f5402(state)
                    def clone():
                        return value_157()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_4aad3f5402, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_4aad3f5402), (state, ))
                value_158 = _roots.keep(value_157())
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_153, value_155, value_156, value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("$ZodNanoID")
                _stmt_stack[-1].append(value_162)
                value_163 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("$ZodNanoID_13065")
                _stmt_stack[-1].append(value_165)
                def value_166():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_917b825d96(state)
                    def clone():
                        return value_166()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_917b825d96, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_917b825d96), (state, ))
                value_167 = _roots.keep(value_166())
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_162, value_164, value_165, value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell("$ZodCUID")
                _stmt_stack[-1].append(value_171)
                value_172 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("$ZodCUID_13663")
                _stmt_stack[-1].append(value_174)
                def value_175():
                    def invoke():
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4(state)
                    def clone():
                        return value_175()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4), (state, ))
                value_176 = _roots.keep(value_175())
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_171, value_173, value_174, value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("$ZodCUID2")
                _stmt_stack[-1].append(value_180)
                value_181 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell("$ZodCUID2_13839")
                _stmt_stack[-1].append(value_183)
                def value_184():
                    def invoke():
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_d3747db0f4(state)
                    def clone():
                        return value_184()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_d3747db0f4, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_d3747db0f4), (state, ))
                value_185 = _roots.keep(value_184())
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_180, value_182, value_183, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("$ZodULID")
                _stmt_stack[-1].append(value_189)
                value_190 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("$ZodULID_14018")
                _stmt_stack[-1].append(value_192)
                def value_193():
                    def invoke():
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_bb8f8fdd3e(state)
                    def clone():
                        return value_193()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_bb8f8fdd3e, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_bb8f8fdd3e), (state, ))
                value_194 = _roots.keep(value_193())
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_189, value_191, value_192, value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("$ZodXID")
                _stmt_stack[-1].append(value_198)
                value_199 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("$ZodXID_14194")
                _stmt_stack[-1].append(value_201)
                def value_202():
                    def invoke():
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7a8ccaa44a(state)
                    def clone():
                        return value_202()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7a8ccaa44a, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7a8ccaa44a), (state, ))
                value_203 = _roots.keep(value_202())
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_198, value_200, value_201, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("$ZodKSUID")
                _stmt_stack[-1].append(value_207)
                value_208 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell("$ZodKSUID_14367")
                _stmt_stack[-1].append(value_210)
                def value_211():
                    def invoke():
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_6e64ed5d28(state)
                    def clone():
                        return value_211()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_6e64ed5d28, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_6e64ed5d28), (state, ))
                value_212 = _roots.keep(value_211())
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_207, value_209, value_210, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("$ZodISODateTime")
                _stmt_stack[-1].append(value_216)
                value_217 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell("$ZodISODateTime_14546")
                _stmt_stack[-1].append(value_219)
                def value_220():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24(state)
                    def clone():
                        return value_220()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24), (state, ))
                value_221 = _roots.keep(value_220())
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_216, value_218, value_219, value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell("$ZodISODate")
                _stmt_stack[-1].append(value_225)
                value_226 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell("$ZodISODate_14745")
                _stmt_stack[-1].append(value_228)
                def value_229():
                    def invoke():
                        return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee(state)
                    def clone():
                        return value_229()
                    return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee), (state, ))
                value_230 = _roots.keep(value_229())
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_225, value_227, value_228, value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell("$ZodISOTime")
                _stmt_stack[-1].append(value_234)
                value_235 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell("$ZodISOTime_14927")
                _stmt_stack[-1].append(value_237)
                def value_238():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4(state)
                    def clone():
                        return value_238()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4), (state, ))
                value_239 = _roots.keep(value_238())
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_234, value_236, value_237, value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell("$ZodISODuration")
                _stmt_stack[-1].append(value_243)
                value_244 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("$ZodISODuration_15114")
                _stmt_stack[-1].append(value_246)
                def value_247():
                    def invoke():
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230(state)
                    def clone():
                        return value_247()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230), (state, ))
                value_248 = _roots.keep(value_247())
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_243, value_245, value_246, value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell("$ZodIPv4")
                _stmt_stack[-1].append(value_252)
                value_253 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell("$ZodIPv4_15308")
                _stmt_stack[-1].append(value_255)
                def value_256():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb(state)
                    def clone():
                        return value_256()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb), (state, ))
                value_257 = _roots.keep(value_256())
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_252, value_254, value_255, value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("isValidIPv6")
                _stmt_stack[-1].append(value_261)
                value_262 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("isValidIPv6_15927")
                _stmt_stack[-1].append(value_264)
                def value_265():
                    def invoke():
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3(state)
                    def clone():
                        return value_265()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3), (state, ))
                value_266 = _roots.keep(value_265())
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_261, value_263, value_264, value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell("$ZodIPv6")
                _stmt_stack[-1].append(value_270)
                value_271 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell("$ZodIPv6_16065")
                _stmt_stack[-1].append(value_273)
                def value_274():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_66d292779b(state)
                    def clone():
                        return value_274()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_66d292779b, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_66d292779b), (state, ))
                value_275 = _roots.keep(value_274())
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_270, value_272, value_273, value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell("$ZodMAC")
                _stmt_stack[-1].append(value_279)
                value_280 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell("$ZodMAC_16558")
                _stmt_stack[-1].append(value_282)
                def value_283():
                    def invoke():
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_87c189f614(state)
                    def clone():
                        return value_283()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_87c189f614, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_87c189f614), (state, ))
                value_284 = _roots.keep(value_283())
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_279, value_281, value_282, value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell("$ZodCIDRv4")
                _stmt_stack[-1].append(value_288)
                value_289 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell("$ZodCIDRv4_16746")
                _stmt_stack[-1].append(value_291)
                def value_292():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc(state)
                    def clone():
                        return value_292()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc), (state, ))
                value_293 = _roots.keep(value_292())
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_288, value_290, value_291, value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell("isValidCIDRv6")
                _stmt_stack[-1].append(value_297)
                value_298 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell("isValidCIDRv6_16931")
                _stmt_stack[-1].append(value_300)
                def value_301():
                    def invoke():
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6(state)
                    def clone():
                        return value_301()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6), (state, ))
                value_302 = _roots.keep(value_301())
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_297, value_299, value_300, value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell("$ZodCIDRv6")
                _stmt_stack[-1].append(value_306)
                value_307 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell("$ZodCIDRv6_17323")
                _stmt_stack[-1].append(value_309)
                def value_310():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2(state)
                    def clone():
                        return value_310()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2), (state, ))
                value_311 = _roots.keep(value_310())
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_306, value_308, value_309, value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell("isValidBase64")
                _stmt_stack[-1].append(value_315)
                value_316 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell("isValidBase64_17932")
                _stmt_stack[-1].append(value_318)
                def value_319():
                    def invoke():
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_662f952b35(state)
                    def clone():
                        return value_319()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_662f952b35, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_662f952b35), (state, ))
                value_320 = _roots.keep(value_319())
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_315, value_317, value_318, value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell("base64Charset")
                _stmt_stack[-1].append(value_324)
                value_325 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell(value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell("base64Charset_18496")
                _stmt_stack[-1].append(value_327)
                def value_328():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84(state)
                    def clone():
                        return value_328()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84), (state, ))
                value_329 = _roots.keep(value_328())
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_324, value_326, value_327, value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell("$ZodBase64")
                _stmt_stack[-1].append(value_333)
                value_334 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell(value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell("$ZodBase64_18551")
                _stmt_stack[-1].append(value_336)
                def value_337():
                    def invoke():
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce(state)
                    def clone():
                        return value_337()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce), (state, ))
                value_338 = _roots.keep(value_337())
                value_339 = _Cell(value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_333, value_335, value_336, value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = _Cell(value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell("base64urlCharset")
                _stmt_stack[-1].append(value_342)
                value_343 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_343)
                value_344 = _Cell(value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell("base64urlCharset_19259")
                _stmt_stack[-1].append(value_345)
                def value_346():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_a1e90768ac(state)
                    def clone():
                        return value_346()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_a1e90768ac, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_a1e90768ac), (state, ))
                value_347 = _roots.keep(value_346())
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_342, value_344, value_345, value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell("isValidBase64URL")
                _stmt_stack[-1].append(value_351)
                value_352 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell(value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell("isValidBase64URL_19314")
                _stmt_stack[-1].append(value_354)
                def value_355():
                    def invoke():
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_3f5279f4e9(state)
                    def clone():
                        return value_355()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_3f5279f4e9, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_3f5279f4e9), (state, ))
                value_356 = _roots.keep(value_355())
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_351, value_353, value_354, value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell("$ZodBase64URL")
                _stmt_stack[-1].append(value_360)
                value_361 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell("$ZodBase64URL_19595")
                _stmt_stack[-1].append(value_363)
                def value_364():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d(state)
                    def clone():
                        return value_364()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d), (state, ))
                value_365 = _roots.keep(value_364())
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_360, value_362, value_363, value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell("$ZodE164")
                _stmt_stack[-1].append(value_369)
                value_370 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_370)
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                value_372 = _Cell("$ZodE164_20091")
                _stmt_stack[-1].append(value_372)
                def value_373():
                    def invoke():
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2(state)
                    def clone():
                        return value_373()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2), (state, ))
                value_374 = _roots.keep(value_373())
                value_375 = _Cell(value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_369, value_371, value_372, value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell("isValidCreditCard")
                _stmt_stack[-1].append(value_378)
                value_379 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell("isValidCreditCard_20746")
                _stmt_stack[-1].append(value_381)
                def value_382():
                    def invoke():
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f(state)
                    def clone():
                        return value_382()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f), (state, ))
                value_383 = _roots.keep(value_382())
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_378, value_380, value_381, value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell("$ZodCreditCard")
                _stmt_stack[-1].append(value_387)
                value_388 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell("$ZodCreditCard_20906")
                _stmt_stack[-1].append(value_390)
                def value_391():
                    def invoke():
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_529b9b0706(state)
                    def clone():
                        return value_391()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_529b9b0706, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_529b9b0706), (state, ))
                value_392 = _roots.keep(value_391())
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_387, value_389, value_390, value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell("isValidIBAN")
                _stmt_stack[-1].append(value_396)
                value_397 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_397)
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell("isValidIBAN_22191")
                _stmt_stack[-1].append(value_399)
                def value_400():
                    def invoke():
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de(state)
                    def clone():
                        return value_400()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de), (state, ))
                value_401 = _roots.keep(value_400())
                value_402 = _Cell(value_401)
                _stmt_stack[-1].append(value_402)
                value_403 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_396, value_398, value_399, value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = _Cell(value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell("$ZodIBAN")
                _stmt_stack[-1].append(value_405)
                value_406 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell("$ZodIBAN_22318")
                _stmt_stack[-1].append(value_408)
                def value_409():
                    def invoke():
                        return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80(state)
                    def clone():
                        return value_409()
                    return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80), (state, ))
                value_410 = _roots.keep(value_409())
                value_411 = _Cell(value_410)
                _stmt_stack[-1].append(value_411)
                value_412 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_405, value_407, value_408, value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = _Cell("isValidJWT")
                _stmt_stack[-1].append(value_414)
                value_415 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_415)
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell("isValidJWT_22929")
                _stmt_stack[-1].append(value_417)
                def value_418():
                    def invoke():
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_3f2e56f73f(state)
                    def clone():
                        return value_418()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_3f2e56f73f, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_3f2e56f73f), (state, ))
                value_419 = _roots.keep(value_418())
                value_420 = _Cell(value_419)
                _stmt_stack[-1].append(value_420)
                value_421 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_414, value_416, value_417, value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell("$ZodJWT")
                _stmt_stack[-1].append(value_423)
                value_424 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_424)
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = _Cell("$ZodJWT_23593")
                _stmt_stack[-1].append(value_426)
                def value_427():
                    def invoke():
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e(state)
                    def clone():
                        return value_427()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e), (state, ))
                value_428 = _roots.keep(value_427())
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                value_430 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_423, value_425, value_426, value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell(value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell("$ZodCustomStringFormat")
                _stmt_stack[-1].append(value_432)
                value_433 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_433)
                value_434 = _Cell(value_433)
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell("$ZodCustomStringFormat_24021")
                _stmt_stack[-1].append(value_435)
                def value_436():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_9694131484(state)
                    def clone():
                        return value_436()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_9694131484, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_9694131484), (state, ))
                value_437 = _roots.keep(value_436())
                value_438 = _Cell(value_437)
                _stmt_stack[-1].append(value_438)
                value_439 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_432, value_434, value_435, value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell("$ZodNumber")
                _stmt_stack[-1].append(value_441)
                value_442 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_442)
                value_443 = _Cell(value_442)
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell("$ZodNumber_24471")
                _stmt_stack[-1].append(value_444)
                def value_445():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5(state)
                    def clone():
                        return value_445()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5), (state, ))
                value_446 = _roots.keep(value_445())
                value_447 = _Cell(value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_441, value_443, value_444, value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = _Cell(value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = _Cell("$ZodNumberFormat")
                _stmt_stack[-1].append(value_450)
                value_451 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell(value_451)
                _stmt_stack[-1].append(value_452)
                value_453 = _Cell("$ZodNumberFormat_25447")
                _stmt_stack[-1].append(value_453)
                def value_454():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706(state)
                    def clone():
                        return value_454()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706), (state, ))
                value_455 = _roots.keep(value_454())
                value_456 = _Cell(value_455)
                _stmt_stack[-1].append(value_456)
                value_457 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_450, value_452, value_453, value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell("$ZodBoolean")
                _stmt_stack[-1].append(value_459)
                value_460 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_460)
                value_461 = _Cell(value_460)
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell("$ZodBoolean_25654")
                _stmt_stack[-1].append(value_462)
                def value_463():
                    def invoke():
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_b36124f83e(state)
                    def clone():
                        return value_463()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_b36124f83e, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_b36124f83e), (state, ))
                value_464 = _roots.keep(value_463())
                value_465 = _Cell(value_464)
                _stmt_stack[-1].append(value_465)
                value_466 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_459, value_461, value_462, value_465)
                _stmt_stack[-1].append(value_466)
                value_467 = _Cell(value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = _Cell("$ZodBigInt")
                _stmt_stack[-1].append(value_468)
                value_469 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_469)
                value_470 = _Cell(value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell("$ZodBigInt_26283")
                _stmt_stack[-1].append(value_471)
                def value_472():
                    def invoke():
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6(state)
                    def clone():
                        return value_472()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6), (state, ))
                value_473 = _roots.keep(value_472())
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_468, value_470, value_471, value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = _Cell(value_475)
                _stmt_stack[-1].append(value_476)
                value_477 = _Cell("$ZodBigIntFormat")
                _stmt_stack[-1].append(value_477)
                value_478 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_478)
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                value_480 = _Cell("$ZodBigIntFormat_26892")
                _stmt_stack[-1].append(value_480)
                def value_481():
                    def invoke():
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2(state)
                    def clone():
                        return value_481()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2), (state, ))
                value_482 = _roots.keep(value_481())
                value_483 = _Cell(value_482)
                _stmt_stack[-1].append(value_483)
                value_484 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_477, value_479, value_480, value_483)
                _stmt_stack[-1].append(value_484)
                value_485 = _Cell(value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell("$ZodSymbol")
                _stmt_stack[-1].append(value_486)
                value_487 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_487)
                value_488 = _Cell(value_487)
                _stmt_stack[-1].append(value_488)
                value_489 = _Cell("$ZodSymbol_27099")
                _stmt_stack[-1].append(value_489)
                def value_490():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac(state)
                    def clone():
                        return value_490()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac), (state, ))
                value_491 = _roots.keep(value_490())
                value_492 = _Cell(value_491)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_486, value_488, value_489, value_492)
                _stmt_stack[-1].append(value_493)
                value_494 = _Cell(value_493)
                _stmt_stack[-1].append(value_494)
                value_495 = _Cell("$ZodUndefined")
                _stmt_stack[-1].append(value_495)
                value_496 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_496)
                value_497 = _Cell(value_496)
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell("$ZodUndefined_27545")
                _stmt_stack[-1].append(value_498)
                def value_499():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_b1b2793036(state)
                    def clone():
                        return value_499()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_b1b2793036, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_b1b2793036), (state, ))
                value_500 = _roots.keep(value_499())
                value_501 = _Cell(value_500)
                _stmt_stack[-1].append(value_501)
                value_502 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_495, value_497, value_498, value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell(value_502)
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell("$ZodNull")
                _stmt_stack[-1].append(value_504)
                value_505 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell(value_505)
                _stmt_stack[-1].append(value_506)
                value_507 = _Cell("$ZodNull_28091")
                _stmt_stack[-1].append(value_507)
                def value_508():
                    def invoke():
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c(state)
                    def clone():
                        return value_508()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c), (state, ))
                value_509 = _roots.keep(value_508())
                value_510 = _Cell(value_509)
                _stmt_stack[-1].append(value_510)
                value_511 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_504, value_506, value_507, value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell(value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell("$ZodAny")
                _stmt_stack[-1].append(value_513)
                value_514 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell(value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell("$ZodAny_28598")
                _stmt_stack[-1].append(value_516)
                def value_517():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b(state)
                    def clone():
                        return value_517()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b), (state, ))
                value_518 = _roots.keep(value_517())
                value_519 = _Cell(value_518)
                _stmt_stack[-1].append(value_519)
                value_520 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_513, value_515, value_516, value_519)
                _stmt_stack[-1].append(value_520)
                value_521 = _Cell(value_520)
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell("$ZodUnknown")
                _stmt_stack[-1].append(value_522)
                value_523 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_523)
                value_524 = _Cell(value_523)
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell("$ZodUnknown_28759")
                _stmt_stack[-1].append(value_525)
                def value_526():
                    def invoke():
                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24(state)
                    def clone():
                        return value_526()
                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24), (state, ))
                value_527 = _roots.keep(value_526())
                value_528 = _Cell(value_527)
                _stmt_stack[-1].append(value_528)
                value_529 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_522, value_524, value_525, value_528)
                _stmt_stack[-1].append(value_529)
                value_530 = _Cell(value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = _Cell("$ZodNever")
                _stmt_stack[-1].append(value_531)
                value_532 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_532)
                value_533 = _Cell(value_532)
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell("$ZodNever_28928")
                _stmt_stack[-1].append(value_534)
                def value_535():
                    def invoke():
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_d5462a0302(state)
                    def clone():
                        return value_535()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_d5462a0302, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_d5462a0302), (state, ))
                value_536 = _roots.keep(value_535())
                value_537 = _Cell(value_536)
                _stmt_stack[-1].append(value_537)
                value_538 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_531, value_533, value_534, value_537)
                _stmt_stack[-1].append(value_538)
                value_539 = _Cell(value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell("$ZodVoid")
                _stmt_stack[-1].append(value_540)
                value_541 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_541)
                value_542 = _Cell(value_541)
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell("$ZodVoid_29282")
                _stmt_stack[-1].append(value_543)
                def value_544():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992(state)
                    def clone():
                        return value_544()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992), (state, ))
                value_545 = _roots.keep(value_544())
                value_546 = _Cell(value_545)
                _stmt_stack[-1].append(value_546)
                value_547 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_540, value_542, value_543, value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell("$ZodDate")
                _stmt_stack[-1].append(value_549)
                value_550 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(value_550)
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell("$ZodDate_29725")
                _stmt_stack[-1].append(value_552)
                def value_553():
                    def invoke():
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_9edfe89ae7(state)
                    def clone():
                        return value_553()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_9edfe89ae7, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_9edfe89ae7), (state, ))
                value_554 = _roots.keep(value_553())
                value_555 = _Cell(value_554)
                _stmt_stack[-1].append(value_555)
                value_556 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_549, value_551, value_552, value_555)
                _stmt_stack[-1].append(value_556)
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = _Cell("$ZodArray")
                _stmt_stack[-1].append(value_558)
                value_559 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell("$ZodArray_31920")
                _stmt_stack[-1].append(value_561)
                def value_562():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_b182083da3(state)
                    def clone():
                        return value_562()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_b182083da3, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_b182083da3), (state, ))
                value_563 = _roots.keep(value_562())
                value_564 = _Cell(value_563)
                _stmt_stack[-1].append(value_564)
                value_565 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_558, value_560, value_561, value_564)
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell(value_565)
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell("$ZodObject")
                _stmt_stack[-1].append(value_567)
                value_568 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_568)
                value_569 = _Cell(value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell("$ZodObject_38084")
                _stmt_stack[-1].append(value_570)
                def value_571():
                    def invoke():
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2(state)
                    def clone():
                        return value_571()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2), (state, ))
                value_572 = _roots.keep(value_571())
                value_573 = _Cell(value_572)
                _stmt_stack[-1].append(value_573)
                value_574 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_567, value_569, value_570, value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = _Cell(value_574)
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell("$ZodObjectJIT")
                _stmt_stack[-1].append(value_576)
                value_577 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_577)
                value_578 = _Cell(value_577)
                _stmt_stack[-1].append(value_578)
                value_579 = _Cell("$ZodObjectJIT_41605")
                _stmt_stack[-1].append(value_579)
                def value_580():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134(state)
                    def clone():
                        return value_580()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134), (state, ))
                value_581 = _roots.keep(value_580())
                value_582 = _Cell(value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_576, value_578, value_579, value_582)
                _stmt_stack[-1].append(value_583)
                value_584 = _Cell(value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = _Cell("$ZodUnion")
                _stmt_stack[-1].append(value_585)
                value_586 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_586)
                value_587 = _Cell(value_586)
                _stmt_stack[-1].append(value_587)
                value_588 = _Cell("$ZodUnion_47880")
                _stmt_stack[-1].append(value_588)
                def value_589():
                    def invoke():
                        return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b(state)
                    def clone():
                        return value_589()
                    return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b), (state, ))
                value_590 = _roots.keep(value_589())
                value_591 = _Cell(value_590)
                _stmt_stack[-1].append(value_591)
                value_592 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_585, value_587, value_588, value_591)
                _stmt_stack[-1].append(value_592)
                value_593 = _Cell(value_592)
                _stmt_stack[-1].append(value_593)
                value_594 = _Cell("$ZodXor")
                _stmt_stack[-1].append(value_594)
                value_595 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_595)
                value_596 = _Cell(value_595)
                _stmt_stack[-1].append(value_596)
                value_597 = _Cell("$ZodXor_50860")
                _stmt_stack[-1].append(value_597)
                def value_598():
                    def invoke():
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_1f55ef87d5(state)
                    def clone():
                        return value_598()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_1f55ef87d5, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_1f55ef87d5), (state, ))
                value_599 = _roots.keep(value_598())
                value_600 = _Cell(value_599)
                _stmt_stack[-1].append(value_600)
                value_601 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_594, value_596, value_597, value_600)
                _stmt_stack[-1].append(value_601)
                value_602 = _Cell(value_601)
                _stmt_stack[-1].append(value_602)
                value_603 = _Cell("getDiscriminatedOption")
                _stmt_stack[-1].append(value_603)
                value_604 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_604)
                value_605 = _Cell(value_604)
                _stmt_stack[-1].append(value_605)
                value_606 = _Cell("getDiscriminatedOption_51972")
                _stmt_stack[-1].append(value_606)
                def value_607():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a(state)
                    def clone():
                        return value_607()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a), (state, ))
                value_608 = _roots.keep(value_607())
                value_609 = _Cell(value_608)
                _stmt_stack[-1].append(value_609)
                value_610 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_603, value_605, value_606, value_609)
                _stmt_stack[-1].append(value_610)
                value_611 = _Cell(value_610)
                _stmt_stack[-1].append(value_611)
                value_612 = _Cell("$ZodDiscriminatedUnion")
                _stmt_stack[-1].append(value_612)
                value_613 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_613)
                value_614 = _Cell(value_613)
                _stmt_stack[-1].append(value_614)
                value_615 = _Cell("$ZodDiscriminatedUnion_53126")
                _stmt_stack[-1].append(value_615)
                def value_616():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_1395b0f0de(state)
                    def clone():
                        return value_616()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_1395b0f0de, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_1395b0f0de), (state, ))
                value_617 = _roots.keep(value_616())
                value_618 = _Cell(value_617)
                _stmt_stack[-1].append(value_618)
                value_619 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_612, value_614, value_615, value_618)
                _stmt_stack[-1].append(value_619)
                value_620 = _Cell(value_619)
                _stmt_stack[-1].append(value_620)
                value_621 = _Cell("$ZodIntersection")
                _stmt_stack[-1].append(value_621)
                value_622 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_622)
                value_623 = _Cell(value_622)
                _stmt_stack[-1].append(value_623)
                value_624 = _Cell("$ZodIntersection_56400")
                _stmt_stack[-1].append(value_624)
                def value_625():
                    def invoke():
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_266369a075(state)
                    def clone():
                        return value_625()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_266369a075, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_266369a075), (state, ))
                value_626 = _roots.keep(value_625())
                value_627 = _Cell(value_626)
                _stmt_stack[-1].append(value_627)
                value_628 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_621, value_623, value_624, value_627)
                _stmt_stack[-1].append(value_628)
                value_629 = _Cell(value_628)
                _stmt_stack[-1].append(value_629)
                value_630 = _Cell("mergeValues")
                _stmt_stack[-1].append(value_630)
                value_631 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_631)
                value_632 = _Cell(value_631)
                _stmt_stack[-1].append(value_632)
                value_633 = _Cell("mergeValues_57106")
                _stmt_stack[-1].append(value_633)
                def value_634():
                    def invoke():
                        return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f(state)
                    def clone():
                        return value_634()
                    return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f), (state, ))
                value_635 = _roots.keep(value_634())
                value_636 = _Cell(value_635)
                _stmt_stack[-1].append(value_636)
                value_637 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_630, value_632, value_633, value_636)
                _stmt_stack[-1].append(value_637)
                value_638 = _Cell(value_637)
                _stmt_stack[-1].append(value_638)
                value_639 = _Cell("$ZodTuple")
                _stmt_stack[-1].append(value_639)
                value_640 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_640)
                value_641 = _Cell(value_640)
                _stmt_stack[-1].append(value_641)
                value_642 = _Cell("$ZodTuple_61101")
                _stmt_stack[-1].append(value_642)
                def value_643():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775(state)
                    def clone():
                        return value_643()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775), (state, ))
                value_644 = _roots.keep(value_643())
                value_645 = _Cell(value_644)
                _stmt_stack[-1].append(value_645)
                value_646 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_639, value_641, value_642, value_645)
                _stmt_stack[-1].append(value_646)
                value_647 = _Cell(value_646)
                _stmt_stack[-1].append(value_647)
                value_648 = _Cell("$ZodRecord")
                _stmt_stack[-1].append(value_648)
                value_649 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_649)
                value_650 = _Cell(value_649)
                _stmt_stack[-1].append(value_650)
                value_651 = _Cell("$ZodRecord_67048")
                _stmt_stack[-1].append(value_651)
                def value_652():
                    def invoke():
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_54770784f0(state)
                    def clone():
                        return value_652()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_54770784f0, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_54770784f0), (state, ))
                value_653 = _roots.keep(value_652())
                value_654 = _Cell(value_653)
                _stmt_stack[-1].append(value_654)
                value_655 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_648, value_650, value_651, value_654)
                _stmt_stack[-1].append(value_655)
                value_656 = _Cell(value_655)
                _stmt_stack[-1].append(value_656)
                value_657 = _Cell("$ZodMap")
                _stmt_stack[-1].append(value_657)
                value_658 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_658)
                value_659 = _Cell(value_658)
                _stmt_stack[-1].append(value_659)
                value_660 = _Cell("$ZodMap_75325")
                _stmt_stack[-1].append(value_660)
                def value_661():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be(state)
                    def clone():
                        return value_661()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be), (state, ))
                value_662 = _roots.keep(value_661())
                value_663 = _Cell(value_662)
                _stmt_stack[-1].append(value_663)
                value_664 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_657, value_659, value_660, value_663)
                _stmt_stack[-1].append(value_664)
                value_665 = _Cell(value_664)
                _stmt_stack[-1].append(value_665)
                value_666 = _Cell("$ZodSet")
                _stmt_stack[-1].append(value_666)
                value_667 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_667)
                value_668 = _Cell(value_667)
                _stmt_stack[-1].append(value_668)
                value_669 = _Cell("$ZodSet_78147")
                _stmt_stack[-1].append(value_669)
                def value_670():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_4cc17ff2b3(state)
                    def clone():
                        return value_670()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_4cc17ff2b3, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_4cc17ff2b3), (state, ))
                value_671 = _roots.keep(value_670())
                value_672 = _Cell(value_671)
                _stmt_stack[-1].append(value_672)
                value_673 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_666, value_668, value_669, value_672)
                _stmt_stack[-1].append(value_673)
                value_674 = _Cell(value_673)
                _stmt_stack[-1].append(value_674)
                value_675 = _Cell("$ZodEnum")
                _stmt_stack[-1].append(value_675)
                value_676 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_676)
                value_677 = _Cell(value_676)
                _stmt_stack[-1].append(value_677)
                value_678 = _Cell("$ZodEnum_79703")
                _stmt_stack[-1].append(value_678)
                def value_679():
                    def invoke():
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_1c7b9e5c4f(state)
                    def clone():
                        return value_679()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_1c7b9e5c4f, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_1c7b9e5c4f), (state, ))
                value_680 = _roots.keep(value_679())
                value_681 = _Cell(value_680)
                _stmt_stack[-1].append(value_681)
                value_682 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_675, value_677, value_678, value_681)
                _stmt_stack[-1].append(value_682)
                value_683 = _Cell(value_682)
                _stmt_stack[-1].append(value_683)
                value_684 = _Cell("$ZodLiteral")
                _stmt_stack[-1].append(value_684)
                value_685 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_685)
                value_686 = _Cell(value_685)
                _stmt_stack[-1].append(value_686)
                value_687 = _Cell("$ZodLiteral_80697")
                _stmt_stack[-1].append(value_687)
                def value_688():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51(state)
                    def clone():
                        return value_688()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51), (state, ))
                value_689 = _roots.keep(value_688())
                value_690 = _Cell(value_689)
                _stmt_stack[-1].append(value_690)
                value_691 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_684, value_686, value_687, value_690)
                _stmt_stack[-1].append(value_691)
                value_692 = _Cell(value_691)
                _stmt_stack[-1].append(value_692)
                value_693 = _Cell("$ZodFile")
                _stmt_stack[-1].append(value_693)
                value_694 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_694)
                value_695 = _Cell(value_694)
                _stmt_stack[-1].append(value_695)
                value_696 = _Cell("$ZodFile_81673")
                _stmt_stack[-1].append(value_696)
                def value_697():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c(state)
                    def clone():
                        return value_697()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c), (state, ))
                value_698 = _roots.keep(value_697())
                value_699 = _Cell(value_698)
                _stmt_stack[-1].append(value_699)
                value_700 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_693, value_695, value_696, value_699)
                _stmt_stack[-1].append(value_700)
                value_701 = _Cell(value_700)
                _stmt_stack[-1].append(value_701)
                value_702 = _Cell("$ZodTransform")
                _stmt_stack[-1].append(value_702)
                value_703 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_703)
                value_704 = _Cell(value_703)
                _stmt_stack[-1].append(value_704)
                value_705 = _Cell("$ZodTransform_82131")
                _stmt_stack[-1].append(value_705)
                def value_706():
                    def invoke():
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_30ecfafef0(state)
                    def clone():
                        return value_706()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_30ecfafef0, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_30ecfafef0), (state, ))
                value_707 = _roots.keep(value_706())
                value_708 = _Cell(value_707)
                _stmt_stack[-1].append(value_708)
                value_709 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_702, value_704, value_705, value_708)
                _stmt_stack[-1].append(value_709)
                value_710 = _Cell(value_709)
                _stmt_stack[-1].append(value_710)
                value_711 = _Cell("$ZodOptional")
                _stmt_stack[-1].append(value_711)
                value_712 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_712)
                value_713 = _Cell(value_712)
                _stmt_stack[-1].append(value_713)
                value_714 = _Cell("$ZodOptional_83342")
                _stmt_stack[-1].append(value_714)
                def value_715():
                    def invoke():
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633(state)
                    def clone():
                        return value_715()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633), (state, ))
                value_716 = _roots.keep(value_715())
                value_717 = _Cell(value_716)
                _stmt_stack[-1].append(value_717)
                value_718 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_711, value_713, value_714, value_717)
                _stmt_stack[-1].append(value_718)
                value_719 = _Cell(value_718)
                _stmt_stack[-1].append(value_719)
                value_720 = _Cell("$ZodExactOptional")
                _stmt_stack[-1].append(value_720)
                value_721 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_721)
                value_722 = _Cell(value_721)
                _stmt_stack[-1].append(value_722)
                value_723 = _Cell("$ZodExactOptional_85015")
                _stmt_stack[-1].append(value_723)
                def value_724():
                    def invoke():
                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32(state)
                    def clone():
                        return value_724()
                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32), (state, ))
                value_725 = _roots.keep(value_724())
                value_726 = _Cell(value_725)
                _stmt_stack[-1].append(value_726)
                value_727 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_720, value_722, value_723, value_726)
                _stmt_stack[-1].append(value_727)
                value_728 = _Cell(value_727)
                _stmt_stack[-1].append(value_728)
                value_729 = _Cell("$ZodNullable")
                _stmt_stack[-1].append(value_729)
                value_730 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_730)
                value_731 = _Cell(value_730)
                _stmt_stack[-1].append(value_731)
                value_732 = _Cell("$ZodNullable_85606")
                _stmt_stack[-1].append(value_732)
                def value_733():
                    def invoke():
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_ebc8b45591(state)
                    def clone():
                        return value_733()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_ebc8b45591, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_ebc8b45591), (state, ))
                value_734 = _roots.keep(value_733())
                value_735 = _Cell(value_734)
                _stmt_stack[-1].append(value_735)
                value_736 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_729, value_731, value_732, value_735)
                _stmt_stack[-1].append(value_736)
                value_737 = _Cell(value_736)
                _stmt_stack[-1].append(value_737)
                value_738 = _Cell("$ZodDefault")
                _stmt_stack[-1].append(value_738)
                value_739 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_739)
                value_740 = _Cell(value_739)
                _stmt_stack[-1].append(value_740)
                value_741 = _Cell("$ZodDefault_86522")
                _stmt_stack[-1].append(value_741)
                def value_742():
                    def invoke():
                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2(state)
                    def clone():
                        return value_742()
                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2), (state, ))
                value_743 = _roots.keep(value_742())
                value_744 = _Cell(value_743)
                _stmt_stack[-1].append(value_744)
                value_745 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_738, value_740, value_741, value_744)
                _stmt_stack[-1].append(value_745)
                value_746 = _Cell(value_745)
                _stmt_stack[-1].append(value_746)
                value_747 = _Cell("$ZodPrefault")
                _stmt_stack[-1].append(value_747)
                value_748 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_748)
                value_749 = _Cell(value_748)
                _stmt_stack[-1].append(value_749)
                value_750 = _Cell("$ZodPrefault_88159")
                _stmt_stack[-1].append(value_750)
                def value_751():
                    def invoke():
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21(state)
                    def clone():
                        return value_751()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21), (state, ))
                value_752 = _roots.keep(value_751())
                value_753 = _Cell(value_752)
                _stmt_stack[-1].append(value_753)
                value_754 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_747, value_749, value_750, value_753)
                _stmt_stack[-1].append(value_754)
                value_755 = _Cell(value_754)
                _stmt_stack[-1].append(value_755)
                value_756 = _Cell("$ZodNonOptional")
                _stmt_stack[-1].append(value_756)
                value_757 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_757)
                value_758 = _Cell(value_757)
                _stmt_stack[-1].append(value_758)
                value_759 = _Cell("$ZodNonOptional_88792")
                _stmt_stack[-1].append(value_759)
                def value_760():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_970ec2b3f0(state)
                    def clone():
                        return value_760()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_970ec2b3f0, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_970ec2b3f0), (state, ))
                value_761 = _roots.keep(value_760())
                value_762 = _Cell(value_761)
                _stmt_stack[-1].append(value_762)
                value_763 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_756, value_758, value_759, value_762)
                _stmt_stack[-1].append(value_763)
                value_764 = _Cell(value_763)
                _stmt_stack[-1].append(value_764)
                value_765 = _Cell("$ZodSuccess")
                _stmt_stack[-1].append(value_765)
                value_766 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_766)
                value_767 = _Cell(value_766)
                _stmt_stack[-1].append(value_767)
                value_768 = _Cell("$ZodSuccess_89722")
                _stmt_stack[-1].append(value_768)
                def value_769():
                    def invoke():
                        return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3(state)
                    def clone():
                        return value_769()
                    return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3), (state, ))
                value_770 = _roots.keep(value_769())
                value_771 = _Cell(value_770)
                _stmt_stack[-1].append(value_771)
                value_772 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_765, value_767, value_768, value_771)
                _stmt_stack[-1].append(value_772)
                value_773 = _Cell(value_772)
                _stmt_stack[-1].append(value_773)
                value_774 = _Cell("$ZodCatch")
                _stmt_stack[-1].append(value_774)
                value_775 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_775)
                value_776 = _Cell(value_775)
                _stmt_stack[-1].append(value_776)
                value_777 = _Cell("$ZodCatch_91284")
                _stmt_stack[-1].append(value_777)
                def value_778():
                    def invoke():
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_d5de12deb5(state)
                    def clone():
                        return value_778()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_d5de12deb5, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_d5de12deb5), (state, ))
                value_779 = _roots.keep(value_778())
                value_780 = _Cell(value_779)
                _stmt_stack[-1].append(value_780)
                value_781 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_774, value_776, value_777, value_780)
                _stmt_stack[-1].append(value_781)
                value_782 = _Cell(value_781)
                _stmt_stack[-1].append(value_782)
                value_783 = _Cell("$ZodNaN")
                _stmt_stack[-1].append(value_783)
                value_784 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_784)
                value_785 = _Cell(value_784)
                _stmt_stack[-1].append(value_785)
                value_786 = _Cell("$ZodNaN_92210")
                _stmt_stack[-1].append(value_786)
                def value_787():
                    def invoke():
                        return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73(state)
                    def clone():
                        return value_787()
                    return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73), (state, ))
                value_788 = _roots.keep(value_787())
                value_789 = _Cell(value_788)
                _stmt_stack[-1].append(value_789)
                value_790 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_783, value_785, value_786, value_789)
                _stmt_stack[-1].append(value_790)
                value_791 = _Cell(value_790)
                _stmt_stack[-1].append(value_791)
                value_792 = _Cell("$ZodPipe")
                _stmt_stack[-1].append(value_792)
                value_793 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_793)
                value_794 = _Cell(value_793)
                _stmt_stack[-1].append(value_794)
                value_795 = _Cell("$ZodPipe_92701")
                _stmt_stack[-1].append(value_795)
                def value_796():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_dee242895d(state)
                    def clone():
                        return value_796()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_dee242895d, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_dee242895d), (state, ))
                value_797 = _roots.keep(value_796())
                value_798 = _Cell(value_797)
                _stmt_stack[-1].append(value_798)
                value_799 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_792, value_794, value_795, value_798)
                _stmt_stack[-1].append(value_799)
                value_800 = _Cell(value_799)
                _stmt_stack[-1].append(value_800)
                value_801 = _Cell("$ZodCodec")
                _stmt_stack[-1].append(value_801)
                value_802 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_802)
                value_803 = _Cell(value_802)
                _stmt_stack[-1].append(value_803)
                value_804 = _Cell("$ZodCodec_94258")
                _stmt_stack[-1].append(value_804)
                def value_805():
                    def invoke():
                        return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a(state)
                    def clone():
                        return value_805()
                    return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a), (state, ))
                value_806 = _roots.keep(value_805())
                value_807 = _Cell(value_806)
                _stmt_stack[-1].append(value_807)
                value_808 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_801, value_803, value_804, value_807)
                _stmt_stack[-1].append(value_808)
                value_809 = _Cell(value_808)
                _stmt_stack[-1].append(value_809)
                value_810 = _Cell("$ZodPreprocess")
                _stmt_stack[-1].append(value_810)
                value_811 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_811)
                value_812 = _Cell(value_811)
                _stmt_stack[-1].append(value_812)
                value_813 = _Cell("$ZodPreprocess_96508")
                _stmt_stack[-1].append(value_813)
                def value_814():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b(state)
                    def clone():
                        return value_814()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b), (state, ))
                value_815 = _roots.keep(value_814())
                value_816 = _Cell(value_815)
                _stmt_stack[-1].append(value_816)
                value_817 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_810, value_812, value_813, value_816)
                _stmt_stack[-1].append(value_817)
                value_818 = _Cell(value_817)
                _stmt_stack[-1].append(value_818)
                value_819 = _Cell("$ZodReadonly")
                _stmt_stack[-1].append(value_819)
                value_820 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_820)
                value_821 = _Cell(value_820)
                _stmt_stack[-1].append(value_821)
                value_822 = _Cell("$ZodReadonly_96639")
                _stmt_stack[-1].append(value_822)
                def value_823():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07(state)
                    def clone():
                        return value_823()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07), (state, ))
                value_824 = _roots.keep(value_823())
                value_825 = _Cell(value_824)
                _stmt_stack[-1].append(value_825)
                value_826 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_819, value_821, value_822, value_825)
                _stmt_stack[-1].append(value_826)
                value_827 = _Cell(value_826)
                _stmt_stack[-1].append(value_827)
                value_828 = _Cell("$ZodTemplateLiteral")
                _stmt_stack[-1].append(value_828)
                value_829 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_829)
                value_830 = _Cell(value_829)
                _stmt_stack[-1].append(value_830)
                value_831 = _Cell("$ZodTemplateLiteral_100168")
                _stmt_stack[-1].append(value_831)
                def value_832():
                    def invoke():
                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a(state)
                    def clone():
                        return value_832()
                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a), (state, ))
                value_833 = _roots.keep(value_832())
                value_834 = _Cell(value_833)
                _stmt_stack[-1].append(value_834)
                value_835 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_828, value_830, value_831, value_834)
                _stmt_stack[-1].append(value_835)
                value_836 = _Cell(value_835)
                _stmt_stack[-1].append(value_836)
                value_837 = _Cell("$ZodFunction")
                _stmt_stack[-1].append(value_837)
                value_838 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_838)
                value_839 = _Cell(value_838)
                _stmt_stack[-1].append(value_839)
                value_840 = _Cell("$ZodFunction_101772")
                _stmt_stack[-1].append(value_840)
                def value_841():
                    def invoke():
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e(state)
                    def clone():
                        return value_841()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e), (state, ))
                value_842 = _roots.keep(value_841())
                value_843 = _Cell(value_842)
                _stmt_stack[-1].append(value_843)
                value_844 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_837, value_839, value_840, value_843)
                _stmt_stack[-1].append(value_844)
                value_845 = _Cell(value_844)
                _stmt_stack[-1].append(value_845)
                value_846 = _Cell("$ZodPromise")
                _stmt_stack[-1].append(value_846)
                value_847 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_847)
                value_848 = _Cell(value_847)
                _stmt_stack[-1].append(value_848)
                value_849 = _Cell("$ZodPromise_104893")
                _stmt_stack[-1].append(value_849)
                def value_850():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_133dd79494(state)
                    def clone():
                        return value_850()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_133dd79494, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_133dd79494), (state, ))
                value_851 = _roots.keep(value_850())
                value_852 = _Cell(value_851)
                _stmt_stack[-1].append(value_852)
                value_853 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_846, value_848, value_849, value_852)
                _stmt_stack[-1].append(value_853)
                value_854 = _Cell(value_853)
                _stmt_stack[-1].append(value_854)
                value_855 = _Cell("$ZodLazy")
                _stmt_stack[-1].append(value_855)
                value_856 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_856)
                value_857 = _Cell(value_856)
                _stmt_stack[-1].append(value_857)
                value_858 = _Cell("$ZodLazy_105189")
                _stmt_stack[-1].append(value_858)
                def value_859():
                    def invoke():
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_216e94205d(state)
                    def clone():
                        return value_859()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_216e94205d, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_216e94205d), (state, ))
                value_860 = _roots.keep(value_859())
                value_861 = _Cell(value_860)
                _stmt_stack[-1].append(value_861)
                value_862 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_855, value_857, value_858, value_861)
                _stmt_stack[-1].append(value_862)
                value_863 = _Cell(value_862)
                _stmt_stack[-1].append(value_863)
                value_864 = _Cell("$ZodCustom")
                _stmt_stack[-1].append(value_864)
                value_865 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                _stmt_stack[-1].append(value_865)
                value_866 = _Cell(value_865)
                _stmt_stack[-1].append(value_866)
                value_867 = _Cell("$ZodCustom_106209")
                _stmt_stack[-1].append(value_867)
                def value_868():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad(state)
                    def clone():
                        return value_868()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad), (state, ))
                value_869 = _roots.keep(value_868())
                value_870 = _Cell(value_869)
                _stmt_stack[-1].append(value_870)
                value_871 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_864, value_866, value_867, value_870)
                _stmt_stack[-1].append(value_871)
                value_872 = _Cell(value_871)
                _stmt_stack[-1].append(value_872)
                value_873 = _roots.keep(_Vector([value_9, value_18, value_26, value_35, value_44, value_53, value_62, value_71, value_80, value_89, value_98, value_107, value_116, value_125, value_134, value_143, value_152, value_161, value_170, value_179, value_188, value_197, value_206, value_215, value_224, value_233, value_242, value_251, value_260, value_269, value_278, value_287, value_296, value_305, value_314, value_323, value_332, value_341, value_350, value_359, value_368, value_377, value_386, value_395, value_404, value_413, value_422, value_431, value_440, value_449, value_458, value_467, value_476, value_485, value_494, value_503, value_512, value_521, value_530, value_539, value_548, value_557, value_566, value_575, value_584, value_593, value_602, value_611, value_620, value_629, value_638, value_647, value_656, value_665, value_674, value_683, value_692, value_701, value_710, value_719, value_728, value_737, value_746, value_755, value_764, value_773, value_782, value_791, value_800, value_809, value_818, value_827, value_836, value_845, value_854, value_863, value_872], 97))
                local_t2p_l1406_76b3f97177_873 = _roots.bind(_Cell(value_873))
            except (_Return, _Thrown) as _stmt_error:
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
                value_875 = local_t2p_l1406_76b3f97177_873
                _roots.operands[0].append(value_875)
                return value_875
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa553f5414 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa553f5414(state, local_t2p_l1437_9a268fad33_0, local_t2p_l1438_abc0c0ef06_1, local_t2p_l1439_1cd52adf1f_2, local_t2p_l1440_c582685831_3, local_t2p_l1441_1104785d51_4, local_t2p_l1442_929abd217e_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa553f5414"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa553f5414, unit_2128f912f635, unit_978244ecfe9e, unit_a28d0c353178, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa553f5414:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa553f5414 = True
    with state._heap.frame(state, (local_t2p_l1437_9a268fad33_0, local_t2p_l1438_abc0c0ef06_1, local_t2p_l1439_1cd52adf1f_2, local_t2p_l1440_c582685831_3, local_t2p_l1441_1104785d51_4, local_t2p_l1442_929abd217e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1442_929abd217e_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1442_929abd217e_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1437_9a268fad33_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1438_abc0c0ef06_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1439_1cd52adf1f_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1440_c582685831_3.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1441_1104785d51_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        def value_24(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_25 = capture0.get()
                                value_26 = _Cell(value_25)
                                value_27 = capture1.get()
                                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                                value_29 = _Cell(value_28)
                                value_30 = capture2.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture3.get()
                                value_33 = _Cell(value_32)
                                value_34 = capture4.get()
                                value_35 = _Cell(value_34)
                                return value_24(value_26, value_29, value_31, value_33, value_35)
                            return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_36 = _roots.keep(value_24(value_15, value_17, value_19, value_21, value_23))
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = local_t2p_l1442_929abd217e_5.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1437_9a268fad33_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1438_abc0c0ef06_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l1439_1cd52adf1f_2.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l1440_c582685831_3.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l1441_1104785d51_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_97cb463372(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture1.get()
                                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                                value_56 = _Cell(value_55)
                                value_57 = capture2.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture3.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture4.get()
                                value_62 = _Cell(value_61)
                                return value_51(value_53, value_56, value_58, value_60, value_62)
                            return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_97cb463372, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_97cb463372), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_63 = _roots.keep(value_51(value_42, value_44, value_46, value_48, value_50))
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_64)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56(state, local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1, local_t2p_l1451_1d76c18c75_2, local_t2p_l1452_e5cf3b933a_3, local_t2p_l1453_f235627b99_4, local_t2p_l1454_ea662182fb_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56 = True
    with state._heap.frame(state, (local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1, local_t2p_l1451_1d76c18c75_2, local_t2p_l1452_e5cf3b933a_3, local_t2p_l1453_f235627b99_4, local_t2p_l1454_ea662182fb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1455_12aa55b642_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1455_12aa55b642_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1455_12aa55b642_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "attachSchema"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1456_c9ca9afa10_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1456_c9ca9afa10_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1455_12aa55b642_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1456_c9ca9afa10_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1457_fed9838c88_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1457_fed9838c88_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l1457_fed9838c88_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1455_12aa55b642_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1456_c9ca9afa10_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l1450_b5967a632e_1.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("issues")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1452_e5cf3b933a_3.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l1449_bccc8241d6_0.get()
                            _stmt_stack[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_34, value_38, value_41], 3))
                            local_t2p_l1458_85e10000f8_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l1458_85e10000f8_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1454_ea662182fb_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l1449_bccc8241d6_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l1450_b5967a632e_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l1451_1d76c18c75_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l1452_e5cf3b933a_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1453_f235627b99_4.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_a661643188(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture3.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture4.get()
                        value_72 = _Cell(value_71)
                        return value_61(value_63, value_66, value_68, value_70, value_72)
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_a661643188, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_a661643188), (state, capture0, capture1, capture2, capture3, capture4,))
                value_73 = _roots.keep(value_61(value_52, value_54, value_56, value_58, value_60))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5(state, local_t2p_l1520_c39725d8eb_0, local_t2p_l1521_01997123cb_1, local_t2p_l1522_212f692a1a_2, local_t2p_l1523_60ece38d42_3, local_t2p_l1524_0d5aecad37_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5, unit_af5bb352bec5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5 = True
    with state._heap.frame(state, (local_t2p_l1520_c39725d8eb_0, local_t2p_l1521_01997123cb_1, local_t2p_l1522_212f692a1a_2, local_t2p_l1523_60ece38d42_3, local_t2p_l1524_0d5aecad37_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1520_c39725d8eb_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1524_0d5aecad37_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1521_01997123cb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1522_212f692a1a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_6f7cad195e(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc73e7656 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8bc73e7656(state, local_t2p_l1783_c846255eaf_0, local_t2p_l1784_efa9f9f464_1, local_t2p_l1785_f7aec42a27_2, local_t2p_l1786_18075c2c29_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8bc73e7656"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc73e7656, unit_2128f912f635, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc73e7656:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc73e7656 = True
    with state._heap.frame(state, (local_t2p_l1783_c846255eaf_0, local_t2p_l1784_efa9f9f464_1, local_t2p_l1785_f7aec42a27_2, local_t2p_l1786_18075c2c29_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l1787_4c4167fdca_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1787_4c4167fdca_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1787_4c4167fdca_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "hide"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1788_4e6c2848ab_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1788_4e6c2848ab_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1787_4c4167fdca_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1788_4e6c2848ab_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1789_cf36b144ac_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1789_cf36b144ac_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1789_cf36b144ac_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1787_4c4167fdca_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1788_4e6c2848ab_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l1786_18075c2c29_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = "~standard"
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:5743")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("standardProps")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(1.0)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("function standardProps(inst) {\n    return {\n        validate: (value) => {\n            const ctx = { async: false };\n            try {\n                const r = inst._zod.run({ value, issues: [] }, ctx);\n                if (!(r instanceof Promise))\n                    return toStandardResult(r, ctx);\n            }\n            catch (_) { }\n            // async function so a synchronously throwing check rejects instead of escaping validate\n            return validateAsync(inst, value);\n        },\n        vendor: \"zod\",\n        version: 1,\n    };\n}")
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            def value_39():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_39()
                                return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee), (state, ))
                            value_40 = _roots.keep(value_39())
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_33, value_34, value_35, value_36, value_37, value_38, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                try:
                                    value_46 = local_t2p_l1786_18075c2c29_3.get()
                                    value_47 = _Cell(value_46)
                                    value_48 = _Vector([value_47], 1)
                                    local_t2p_l1790_450274f35e_48 = _roots.bind(_Cell(value_48))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = _roots.keep(local_t2p_l1790_450274f35e_48)
                                value_51 = value_50
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("standardProps")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_43, value_45, value_52, value_53, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_29, value_32, value_56], 3))
                            local_t2p_l1791_50f7ecbecc_57 = _roots.bind(_Cell(value_57))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l1791_50f7ecbecc_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_64)
                return value_64
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ed50c8af8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ed50c8af8(state, local_t2p_l1805_e6b1443515_0, local_t2p_l1806_b3808705ac_1, local_t2p_l1807_3763327257_2, local_t2p_l1808_8d3b704df6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ed50c8af8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ed50c8af8, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ed50c8af8:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ed50c8af8 = True
    with state._heap.frame(state, (local_t2p_l1805_e6b1443515_0, local_t2p_l1806_b3808705ac_1, local_t2p_l1807_3763327257_2, local_t2p_l1808_8d3b704df6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1808_8d3b704df6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1805_e6b1443515_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1806_b3808705ac_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1807_3763327257_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1808_8d3b704df6_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4e38aebaf2(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_915d95b123 = False
def fn____npm_cache_packages_e149b34141797f1bdf_915d95b123(state, local_t2p_l1859_4515f94886_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_915d95b123"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_915d95b123, unit_0cc707b6e6a3, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_915d95b123:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_915d95b123 = True
    with state._heap.frame(state, (local_t2p_l1859_4515f94886_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1859_4515f94886_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("ctx_5617")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1859_4515f94886_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1859_4515f94886_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_237dba6535(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_237dba6535, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_237dba6535), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f21ea4664 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f21ea4664(state, local_t2p_l2230_93866a0b9b_0, local_t2p_l2231_9b2a490b24_1, local_t2p_l2232_404e9e3f0f_2, local_t2p_l2233_2bdeed0a57_3, local_t2p_l2234_5f94661316_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f21ea4664"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f21ea4664, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f21ea4664:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f21ea4664 = True
    with state._heap.frame(state, (local_t2p_l2230_93866a0b9b_0, local_t2p_l2231_9b2a490b24_1, local_t2p_l2232_404e9e3f0f_2, local_t2p_l2233_2bdeed0a57_3, local_t2p_l2234_5f94661316_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2234_5f94661316_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2235_c0d4f60c97_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2235_c0d4f60c97_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2235_c0d4f60c97_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2235_c0d4f60c97_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2234_5f94661316_4.get()
                                local_t2p_l2236_4678a28fb0_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2236_4678a28fb0_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2237_6750f387a5_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2237_6750f387a5_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("ksuid")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2238_9b79c57cb6_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2238_9b79c57cb6_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2236_4678a28fb0_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2237_6750f387a5_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2238_9b79c57cb6_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l2238_9b79c57cb6_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2235_c0d4f60c97_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2239_37526dad64_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2239_37526dad64_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2239_37526dad64_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2240_ef94eb23d6_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2240_ef94eb23d6_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2239_37526dad64_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2240_ef94eb23d6_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2241_fc2f39dc5b_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2241_fc2f39dc5b_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2241_fc2f39dc5b_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2239_37526dad64_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2240_ef94eb23d6_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2233_2bdeed0a57_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2234_5f94661316_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2242_5801068fa5_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2242_5801068fa5_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f457844d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f457844d9(state, local_t2p_l2344_70d877a1d5_0, local_t2p_l2345_cd29fafb41_1, local_t2p_l2346_a1a331084c_2, local_t2p_l2347_7bbaf5969e_3, local_t2p_l2348_bc727b0b5f_4, local_t2p_l2349_f13839ddf0_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f457844d9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f457844d9, unit_232313f05355, unit_3d0c4d3b503e, unit_6b0841f9b1e1, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f457844d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f457844d9 = True
    with state._heap.frame(state, (local_t2p_l2344_70d877a1d5_0, local_t2p_l2345_cd29fafb41_1, local_t2p_l2346_a1a331084c_2, local_t2p_l2347_7bbaf5969e_3, local_t2p_l2348_bc727b0b5f_4, local_t2p_l2349_f13839ddf0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:15927")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isValidIPv6")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function isValidIPv6(value) {\n    if (!ipv6Alphabet.test(value))\n        return false;\n    return canParseURL(`http://[${value}]`);\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2349_f13839ddf0_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("value")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l2350_da6fda5d85_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l2350_da6fda5d85_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("isValidIPv6")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                value_35 = not (value_34)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                if value_39:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l2349_f13839ddf0_5.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("issues")
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l2351_6554d40a5d_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l2351_6554d40a5d_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l2351_6554d40a5d_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = "push"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                                _stmt_stack[-1].append(value_50)
                                local_t2p_l2352_17d3714f0e_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l2352_17d3714f0e_50)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l2351_6554d40a5d_43
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l2352_17d3714f0e_50
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l2353_543e622721_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l2353_543e622721_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = local_t2p_l2353_543e622721_56
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2351_6554d40a5d_43
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l2352_17d3714f0e_50
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_64)
                                            local_t2p_l2354_660a0812e7_64 = value_64
                                            _roots.scopes[-1].append(local_t2p_l2354_660a0812e7_64)
                                        with _roots.heap.statement_context:
                                            value_66 = local_t2p_l2354_660a0812e7_64
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell("code")
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = "invalid_format"
                                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_67, value_68, value_71)
                                        with _roots.heap.statement_context:
                                            value_73 = local_t2p_l2354_660a0812e7_64
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell("format")
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = "ipv6"
                                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_78)
                                        with _roots.heap.statement_context:
                                            value_80 = local_t2p_l2354_660a0812e7_64
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell("input")
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = local_t2p_l2349_f13839ddf0_5.get()
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell("value")
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_81, value_82, value_87)
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l2354_660a0812e7_64
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell("inst")
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = local_t2p_l2344_70d877a1d5_0.get()
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_93)
                                        with _roots.heap.statement_context:
                                            value_95 = local_t2p_l2354_660a0812e7_64
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell("continue")
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = local_t2p_l2345_cd29fafb41_1.get()
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell("abort")
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                                            value_104 = not (value_103)
                                            value_105 = value_104
                                            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_107)
                                        value_109 = local_t2p_l2354_660a0812e7_64
                                        value_110 = value_109
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _roots.keep(_Vector([value_111], 1))
                                    local_t2p_l2355_3bb19a01d8_112 = _roots.bind(_Cell(value_112))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_114 = _roots.keep(local_t2p_l2355_3bb19a01d8_112)
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = value_117
                    except (_Return, _Thrown) as _stmt_error:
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
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_119)
                return value_119
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cb37401d89 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cb37401d89(state, local_t2p_l2458_3038aeeae7_0, local_t2p_l2459_fbdadc2596_1, local_t2p_l2460_906edaa89e_2, local_t2p_l2461_abb745b547_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cb37401d89"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb37401d89, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb37401d89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb37401d89 = True
    with state._heap.frame(state, (local_t2p_l2458_3038aeeae7_0, local_t2p_l2459_fbdadc2596_1, local_t2p_l2460_906edaa89e_2, local_t2p_l2461_abb745b547_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2461_abb745b547_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2458_3038aeeae7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2459_fbdadc2596_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2461_abb745b547_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2461_abb745b547_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_aeb1784716(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f28e527ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f28e527ae(state, local_t2p_l2484_685fbd6362_0, local_t2p_l2485_7e5f9709db_1, local_t2p_l2486_f5e8b2ce39_2, local_t2p_l2487_86a6c07906_3, local_t2p_l2488_bd340704ae_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f28e527ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f28e527ae, unit_0cc707b6e6a3, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f28e527ae:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f28e527ae = True
    with state._heap.frame(state, (local_t2p_l2484_685fbd6362_0, local_t2p_l2485_7e5f9709db_1, local_t2p_l2486_f5e8b2ce39_2, local_t2p_l2487_86a6c07906_3, local_t2p_l2488_bd340704ae_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2488_bd340704ae_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2489_cb340ed380_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2489_cb340ed380_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2489_cb340ed380_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2489_cb340ed380_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2488_bd340704ae_4.get()
                                local_t2p_l2490_26289bbcad_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2490_26289bbcad_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2491_5427362200_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2491_5427362200_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_a759fb975a.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell("base64Charset")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_25, value_26)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l2492_b9faeb7ac9_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l2492_b9faeb7ac9_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l2490_26289bbcad_19
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l2491_5427362200_22
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2492_b9faeb7ac9_27
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(True)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_30, value_32, value_34, value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = local_t2p_l2492_b9faeb7ac9_27
                                value_38 = value_37
                            value_39 = _roots.keep(value_38)
                        value_18 = value_39
                    else:
                        value_40 = local_t2p_l2489_cb340ed380_9
                        value_18 = value_40
                    value_41 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_42 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l2493_7c5d8d9b30_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l2493_7c5d8d9b30_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l2493_7c5d8d9b30_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "init"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2494_0722de456a_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l2494_0722de456a_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l2493_7c5d8d9b30_45
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l2494_0722de456a_52
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l2495_13b9f85965_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l2495_13b9f85965_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l2495_13b9f85965_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l2493_7c5d8d9b30_45
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2494_0722de456a_52
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    with _roots.heap.scope_context:
                        try:
                            value_66 = local_t2p_l2487_86a6c07906_3.get()
                            value_67 = _Cell(value_66)
                            value_68 = local_t2p_l2488_bd340704ae_4.get()
                            value_69 = _Cell(value_68)
                            value_70 = _Vector([value_67, value_69], 2)
                            local_t2p_l2496_cc2474c345_70 = _roots.bind(_Cell(value_70))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l2496_cc2474c345_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_74)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l2487_86a6c07906_3.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("_zod")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l2497_7055b39e26_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l2497_7055b39e26_80)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = "check"
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                        local_t2p_l2498_a9388efdb3_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l2498_a9388efdb3_83)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_85 = _Cell("")
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(1.0)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell("(payload) => {\n        if (isValidBase64(payload.value))\n            return;\n        payload.issues.push({\n            code: \"invalid_format\",\n            format: \"base64\",\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(False)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(True)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l2487_86a6c07906_3.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l2488_bd340704ae_4.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            def value_94(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_312554776f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_95 = capture0.get()
                                    value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                                    value_97 = _Cell(value_96)
                                    value_98 = capture1.get()
                                    value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                                    value_100 = _Cell(value_99)
                                    return value_94(value_97, value_100)
                                return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_312554776f, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_312554776f), (state, capture0, capture1,))
                            value_101 = _roots.keep(value_94(value_91, value_93))
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_85, value_86, value_87, value_88, value_89, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l2499_5ceae92f47_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l2499_5ceae92f47_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l2497_7055b39e26_80
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l2498_a9388efdb3_83
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l2499_5ceae92f47_103
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = local_t2p_l2499_5ceae92f47_103
                        value_114 = value_113
                    value_115 = _roots.keep(value_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d(state, local_t2p_l2591_aaceddaff7_0, local_t2p_l2592_7f88551ed6_1, local_t2p_l2593_ab8eb839e7_2, local_t2p_l2594_ea5c1a321f_3, local_t2p_l2595_59b0245e7d_4, local_t2p_l2596_227c040324_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d = True
    with state._heap.frame(state, (local_t2p_l2591_aaceddaff7_0, local_t2p_l2592_7f88551ed6_1, local_t2p_l2593_ab8eb839e7_2, local_t2p_l2594_ea5c1a321f_3, local_t2p_l2595_59b0245e7d_4, local_t2p_l2596_227c040324_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2591_aaceddaff7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2592_7f88551ed6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2596_227c040324_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2593_ab8eb839e7_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2594_ea5c1a321f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2596_227c040324_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683(state, local_t2p_l2777_fe9804094c_0, local_t2p_l2778_f72c3ae2ed_1, local_t2p_l2779_f1688a00a4_2, local_t2p_l2780_f94fce7664_3, local_t2p_l2781_9e59dacc4d_4, local_t2p_l2782_f8b153b9a7_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683 = True
    with state._heap.frame(state, (local_t2p_l2777_fe9804094c_0, local_t2p_l2778_f72c3ae2ed_1, local_t2p_l2779_f1688a00a4_2, local_t2p_l2780_f94fce7664_3, local_t2p_l2781_9e59dacc4d_4, local_t2p_l2782_f8b153b9a7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2777_fe9804094c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2778_f72c3ae2ed_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2782_f8b153b9a7_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2779_f1688a00a4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2780_f94fce7664_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2782_f8b153b9a7_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2782_f8b153b9a7_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_5df4940f02(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_227f6faa41 = False
def fn____npm_cache_packages_e149b34141797f1bdf_227f6faa41(state, local_t2p_l2858_a5ea0523f1_0, local_t2p_l2859_3c82ec4b61_1, local_t2p_l2860_cccc1bde53_2, local_t2p_l2861_b70f6fbd49_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_227f6faa41"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_227f6faa41, unit_15117e683c2d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_227f6faa41:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_227f6faa41 = True
    with state._heap.frame(state, (local_t2p_l2858_a5ea0523f1_0, local_t2p_l2859_3c82ec4b61_1, local_t2p_l2860_cccc1bde53_2, local_t2p_l2861_b70f6fbd49_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2861_b70f6fbd49_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2858_a5ea0523f1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2859_3c82ec4b61_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2861_b70f6fbd49_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2861_b70f6fbd49_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_a66398a4da(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24325c5981 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24325c5981(state, local_t2p_l2966_87a1a1fcc1_0, local_t2p_l2967_7e3f89cce7_1, local_t2p_l2968_14d9bf9c0d_2, local_t2p_l2969_b7268b6272_3, local_t2p_l2970_da61af7284_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24325c5981"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24325c5981, unit_31bab27ef392, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24325c5981:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24325c5981 = True
    with state._heap.frame(state, (local_t2p_l2966_87a1a1fcc1_0, local_t2p_l2967_7e3f89cce7_1, local_t2p_l2968_14d9bf9c0d_2, local_t2p_l2969_b7268b6272_3, local_t2p_l2970_da61af7284_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2966_87a1a1fcc1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2970_da61af7284_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2967_7e3f89cce7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2968_14d9bf9c0d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2970_da61af7284_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2970_da61af7284_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_be855fead7(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

def fn____npm_cache_packages_e149b34141797f1bdf_55dc62611f(state, local_t2p_l3036_ba51f21126_0, local_t2p_l3037_3ccd2fb82a_1, local_t2p_l3038_c15ea71d55_2, local_t2p_l3039_8ad486381d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55dc62611f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l3039_8ad486381d_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3036_ba51f21126_0, local_t2p_l3037_3ccd2fb82a_1, local_t2p_l3038_c15ea71d55_2, local_t2p_l3039_8ad486381d_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7401bef33 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7401bef33(state, local_t2p_l3293_21507ef8c5_0, local_t2p_l3294_5eb8c8f3f4_1, local_t2p_l3295_3bf6f7cfa3_2, local_t2p_l3296_79c1228758_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7401bef33"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7401bef33, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7401bef33:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7401bef33 = True
    with state._heap.frame(state, (local_t2p_l3293_21507ef8c5_0, local_t2p_l3294_5eb8c8f3f4_1, local_t2p_l3295_3bf6f7cfa3_2, local_t2p_l3296_79c1228758_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3296_79c1228758_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3293_21507ef8c5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3294_5eb8c8f3f4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3296_79c1228758_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_a14d2e9675(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2961a5c8ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_2961a5c8ea(state, local_t2p_l3425_330ce8f53c_0, local_t2p_l3426_51c0f60b32_1, local_t2p_l3427_fa9da9f98b_2, local_t2p_l3428_2a1a751935_3, local_t2p_l3429_63710d4066_4, local_t2p_l3430_8832e9f036_5, local_t2p_l3431_7efa26e397_6, local_t2p_l3432_b567047241_7, local_t2p_l3433_3dfeed0be0_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2961a5c8ea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2961a5c8ea, unit_232313f05355, unit_571c9e1ba29a, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2961a5c8ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2961a5c8ea = True
    with state._heap.frame(state, (local_t2p_l3425_330ce8f53c_0, local_t2p_l3426_51c0f60b32_1, local_t2p_l3427_fa9da9f98b_2, local_t2p_l3428_2a1a751935_3, local_t2p_l3429_63710d4066_4, local_t2p_l3430_8832e9f036_5, local_t2p_l3431_7efa26e397_6, local_t2p_l3432_b567047241_7, local_t2p_l3433_3dfeed0be0_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:33556")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handlePropertyResult")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(6.0)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("function handlePropertyResult(result, final, key, input, optin, optout) {\n    const isPresent = key in input;\n    const isOptionalOut = optout === \"optional\";\n    // The middle rung means \"absence permitted, nothing supplied in its place\", so an absent key contributes nothing — whatever the schema made of `undefined` is invented, not substituted. Only `optional` reaches this with a value: `defaulted` substitutes, and a schema that isn't optional-out has to keep the key.\n    if (!isPresent && isOptionalOut && optin === \"optional\") {\n        return;\n    }\n    if (result.issues.length) {\n        // For optional-in/out schemas, ignore errors on absent keys.\n        if (optin !== undefined && isOptionalOut && !isPresent) {\n            return;\n        }\n        final.issues.push(...util.prefixIssues(key, result.issues));\n    }\n    if (!isPresent && optin === undefined) {\n        if (!result.issues.length) {\n            final.issues.push({\n                code: \"invalid_type\",\n                expected: \"nonoptional\",\n                input: undefined,\n                path: [key],\n            });\n        }\n        return;\n    }\n    if (result.value === undefined) {\n        if (isPresent || (optin === \"defaulted\" && !isOptionalOut)) {\n            final.value[key] = undefined;\n        }\n    }\n    else {\n        final.value[key] = result.value;\n    }\n}")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_16()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_10, value_11, value_12, value_13, value_14, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l3433_3dfeed0be0_8.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l3426_51c0f60b32_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l3429_63710d4066_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l3425_330ce8f53c_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l3427_fa9da9f98b_2.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l3428_2a1a751935_3.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_24, value_26, value_30, value_32, value_36, value_40], 6))
                        local_t2p_l3434_2dadb68442_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l3434_2dadb68442_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("handlePropertyResult")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_20, value_22, value_45, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_de434090b3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_de434090b3(state, local_t2p_l3435_16ace346fe_0, local_t2p_l3436_7659c0dd3a_1, local_t2p_l3437_6e9effaa11_2, local_t2p_l3438_7e72767801_3, local_t2p_l3439_52c1a563ac_4, local_t2p_l3440_f3d3d34c4e_5, local_t2p_l3441_0678027da0_6, local_t2p_l3442_1323d90cc9_7, local_t2p_l3443_b18d8a1614_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de434090b3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_de434090b3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_de434090b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_de434090b3 = True
    with state._heap.frame(state, (local_t2p_l3435_16ace346fe_0, local_t2p_l3436_7659c0dd3a_1, local_t2p_l3437_6e9effaa11_2, local_t2p_l3438_7e72767801_3, local_t2p_l3439_52c1a563ac_4, local_t2p_l3440_f3d3d34c4e_5, local_t2p_l3441_0678027da0_6, local_t2p_l3442_1323d90cc9_7, local_t2p_l3443_b18d8a1614_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3435_16ace346fe_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3436_7659c0dd3a_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3437_6e9effaa11_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3438_7e72767801_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3439_52c1a563ac_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3443_b18d8a1614_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3440_f3d3d34c4e_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3441_0678027da0_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3443_b18d8a1614_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_2961a5c8ea(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd5ad3a1e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd5ad3a1e3(state, local_t2p_l3485_8a50f1b1b8_0, local_t2p_l3486_cfc5e0bb64_1, local_t2p_l3487_0ae059df84_2, local_t2p_l3488_9ce0153910_3, local_t2p_l3489_24a0ce6706_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd5ad3a1e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd5ad3a1e3, unit_571c9e1ba29a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd5ad3a1e3:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd5ad3a1e3 = True
    with state._heap.frame(state, (local_t2p_l3485_8a50f1b1b8_0, local_t2p_l3486_cfc5e0bb64_1, local_t2p_l3487_0ae059df84_2, local_t2p_l3488_9ce0153910_3, local_t2p_l3489_24a0ce6706_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3485_8a50f1b1b8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3489_24a0ce6706_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3486_cfc5e0bb64_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3487_0ae059df84_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_947c361689(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_416c4ffb61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_416c4ffb61(state, local_t2p_l3709_2d377a3025_0, local_t2p_l3710_0ba0b3652c_1, local_t2p_l3711_16f2f53b3b_2, local_t2p_l3712_0de46df8c1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_416c4ffb61"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_416c4ffb61, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_416c4ffb61:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_416c4ffb61 = True
    with state._heap.frame(state, (local_t2p_l3709_2d377a3025_0, local_t2p_l3710_0ba0b3652c_1, local_t2p_l3711_16f2f53b3b_2, local_t2p_l3712_0de46df8c1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3712_0de46df8c1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3709_2d377a3025_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3710_0ba0b3652c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3712_0de46df8c1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bedf30c1e9(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_86ffb929cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_86ffb929cc(state, local_t2p_l3946_93fa35773b_0, local_t2p_l3947_3bdba7f0fb_1, local_t2p_l3948_6ebfd61db1_2, local_t2p_l3949_d2d2cf3860_3, local_t2p_l3950_97c0fce270_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_86ffb929cc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ffb929cc, unit_4d89f1d7a209, unit_6b0841f9b1e1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ffb929cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ffb929cc = True
    with state._heap.frame(state, (local_t2p_l3946_93fa35773b_0, local_t2p_l3947_3bdba7f0fb_1, local_t2p_l3948_6ebfd61db1_2, local_t2p_l3949_d2d2cf3860_3, local_t2p_l3950_97c0fce270_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l3950_97c0fce270_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("issues")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l3951_5c02dfc732_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l3951_5c02dfc732_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l3951_5c02dfc732_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "map"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l3952_1bfecdb59d_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l3952_1bfecdb59d_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3951_5c02dfc732_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l3952_1bfecdb59d_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l3953_56a970fccb_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l3953_56a970fccb_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l3953_56a970fccb_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l3951_5c02dfc732_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l3952_1bfecdb59d_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = _Cell("")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(1.0)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("(iss) => util.finalizeIssue(iss, ctx, core.config())")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l3946_93fa35773b_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_0638568015(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                    value_40 = _Cell(value_39)
                                    return value_37(value_40)
                                return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_0638568015, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_0638568015), (state, capture0,))
                            value_41 = _roots.keep(value_37(value_36))
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_30, value_31, value_32, value_33, value_34, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l3954_edf888695b_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l3954_edf888695b_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ece87bddbd = False
def fn____npm_cache_packages_e149b34141797f1bdf_ece87bddbd(state, local_t2p_l3960_972edace4e_0, local_t2p_l3961_f2dc350e73_1, local_t2p_l3962_492dc2e43c_2, local_t2p_l3963_092daa4553_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ece87bddbd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ece87bddbd, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ece87bddbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ece87bddbd = True
    with state._heap.frame(state, (local_t2p_l3960_972edace4e_0, local_t2p_l3961_f2dc350e73_1, local_t2p_l3962_492dc2e43c_2, local_t2p_l3963_092daa4553_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3963_092daa4553_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_zod")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("optin")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "defaulted"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee = False
def fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee(state, local_t2p_l4164_58713f1c9c_0, local_t2p_l4165_ac2105b743_1, local_t2p_l4166_c48db76e68_2, local_t2p_l4167_de08d5752e_3, local_t2p_l4168_57de9573f2_4, local_t2p_l4169_1b4bcf0565_5, local_t2p_l4170_065ebe3362_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee = True
    with state._heap.frame(state, (local_t2p_l4164_58713f1c9c_0, local_t2p_l4165_ac2105b743_1, local_t2p_l4166_c48db76e68_2, local_t2p_l4167_de08d5752e_3, local_t2p_l4168_57de9573f2_4, local_t2p_l4169_1b4bcf0565_5, local_t2p_l4170_065ebe3362_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4164_58713f1c9c_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4165_ac2105b743_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4166_c48db76e68_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4170_065ebe3362_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4167_de08d5752e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4168_57de9573f2_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4170_065ebe3362_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4170_065ebe3362_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_747ded1d5e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04644518fb = False
def fn____npm_cache_packages_e149b34141797f1bdf_04644518fb(state, local_t2p_l4236_f57f35920f_0, local_t2p_l4237_3c4a466ad6_1, local_t2p_l4238_faa1db3e32_2, local_t2p_l4239_e758695e12_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04644518fb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04644518fb, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04644518fb:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04644518fb = True
    with state._heap.frame(state, (local_t2p_l4236_f57f35920f_0, local_t2p_l4237_3c4a466ad6_1, local_t2p_l4238_faa1db3e32_2, local_t2p_l4239_e758695e12_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4237_3c4a466ad6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4239_e758695e12_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4236_f57f35920f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4239_e758695e12_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4239_e758695e12_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4239_e758695e12_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4239_e758695e12_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_929d927bb5(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c04ce21c7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_c04ce21c7a(state, local_t2p_l4446_81ce12e2c7_0, local_t2p_l4447_a09d090b09_1, local_t2p_l4448_d10b84f774_2, local_t2p_l4449_4669a2e9bc_3, local_t2p_l4450_900257ba4f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c04ce21c7a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c04ce21c7a, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c04ce21c7a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c04ce21c7a = True
    with state._heap.frame(state, (local_t2p_l4446_81ce12e2c7_0, local_t2p_l4447_a09d090b09_1, local_t2p_l4448_d10b84f774_2, local_t2p_l4449_4669a2e9bc_3, local_t2p_l4450_900257ba4f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4446_81ce12e2c7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4450_900257ba4f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4447_a09d090b09_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4448_d10b84f774_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4450_900257ba4f_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_daa6e22f6e = False
def fn____npm_cache_packages_e149b34141797f1bdf_daa6e22f6e(state, local_t2p_l4549_5b9e5e7599_0, local_t2p_l4550_797ae360c4_1, local_t2p_l4551_617effb96f_2, local_t2p_l4552_d6094fb4fa_3, local_t2p_l4553_494f0a2641_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_daa6e22f6e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_daa6e22f6e, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_a3f5c78ce292, unit_b2f09dbb9d56, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_daa6e22f6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_daa6e22f6e = True
    with state._heap.frame(state, (local_t2p_l4549_5b9e5e7599_0, local_t2p_l4550_797ae360c4_1, local_t2p_l4551_617effb96f_2, local_t2p_l4552_d6094fb4fa_3, local_t2p_l4553_494f0a2641_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4553_494f0a2641_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4554_5568f06666_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l4555_dfb613ac53_9 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_11 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l4554_5568f06666_8.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_14, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l4555_dfb613ac53_9.value = value_16
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_12:
                                if value_12.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4556_bcd08b84a6_16 = _roots.bind(_Cell(value_12.value))
                                        with _roots.heap.statement_context:
                                            value_18 = None
                                            try:
                                                try:
                                                    def value_20():
                                                        with _roots.heap.statement_context:
                                                            value_21 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_23 = local_t2p_l4554_5568f06666_8.get()
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = _Cell(value_23)
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_24)
                                                                except _Thrown as value_22:
                                                                    if value_22.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l4557_5b9507a0be_25 = _roots.bind(_Cell(value_22.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_22:
                                                                value_21 = value_22
                                                            if not isinstance(value_21, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_21):
                                                                        pass
                                                                except BaseException as value_22:
                                                                    value_21 = value_22
                                                            if value_21 is not None:
                                                                raise value_21
                                                    value_20()
                                                except _Thrown as value_19:
                                                    if value_19.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4558_77eaa543f0_26 = _roots.bind(_Cell(value_19.value))
                                                    else:
                                                        raise
                                            except BaseException as value_19:
                                                value_18 = value_19
                                            if not isinstance(value_18, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_18):
                                                        pass
                                                except BaseException as value_19:
                                                    value_18 = value_19
                                            if value_18 is not None:
                                                raise value_18
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l4556_bcd08b84a6_16.get()
                                            _stmt_stack[-1].append(value_28)
                                            raise _Thrown("_exception_e18b50ad06c684", value_28, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_12:
                            value_11 = value_12
                        if not isinstance(value_11, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_11):
                                    pass
                            except BaseException as value_12:
                                value_11 = value_12
                        if value_11 is not None:
                            raise value_11
                    value_29 = local_t2p_l4555_dfb613ac53_9.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
                local_t2p_l4559_501bc7d8f3_30 = value_30
                _roots.scopes[-1].append(local_t2p_l4559_501bc7d8f3_30)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l4560_8ea5ac3946_31 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_33 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l4554_5568f06666_8.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l4560_8ea5ac3946_31.value = value_38
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4561_7d24960294_38 = _roots.bind(_Cell(value_34.value))
                                        with _roots.heap.statement_context:
                                            value_40 = None
                                            try:
                                                try:
                                                    def value_42():
                                                        with _roots.heap.statement_context:
                                                            value_43 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_45 = local_t2p_l4554_5568f06666_8.get()
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = _Cell(value_45)
                                                                        _stmt_stack[-1].append(value_46)
                                                                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_46)
                                                                except _Thrown as value_44:
                                                                    if value_44.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l4562_ca8a54f03f_47 = _roots.bind(_Cell(value_44.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_44:
                                                                value_43 = value_44
                                                            if not isinstance(value_43, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_43):
                                                                        pass
                                                                except BaseException as value_44:
                                                                    value_43 = value_44
                                                            if value_43 is not None:
                                                                raise value_43
                                                    value_42()
                                                except _Thrown as value_41:
                                                    if value_41.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4563_65bb8caf38_48 = _roots.bind(_Cell(value_41.value))
                                                    else:
                                                        raise
                                            except BaseException as value_41:
                                                value_40 = value_41
                                            if not isinstance(value_40, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_40):
                                                        pass
                                                except BaseException as value_41:
                                                    value_40 = value_41
                                            if value_40 is not None:
                                                raise value_40
                                        _stmt_stack.append([])
                                        try:
                                            value_50 = local_t2p_l4561_7d24960294_38.get()
                                            _stmt_stack[-1].append(value_50)
                                            raise _Thrown("_exception_e18b50ad06c684", value_50, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_34:
                            value_33 = value_34
                        if not isinstance(value_33, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_33):
                                    pass
                            except BaseException as value_34:
                                value_33 = value_34
                        if value_33 is not None:
                            raise value_33
                    value_51 = local_t2p_l4560_8ea5ac3946_31.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                local_t2p_l4564_fbad4fa3b9_52 = value_52
                _roots.scopes[-1].append(local_t2p_l4564_fbad4fa3b9_52)
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l4554_5568f06666_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(2.0)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_55, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:58915")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("handleIntersectionResults")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(3.0)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("function handleIntersectionResults(result, left, right) {\n    // Track which side(s) reject each key. A key rejection is reported only when BOTH sides reject it, so a key owned by one branch survives the other's key schema. strictObject reports these as unrecognized_keys; a record with an open key schema reports one invalid_key per key.\n    const unrecKeys = new Map();\n    let unrecIssue;\n    const keyIssues = new Map();\n    const collect = (iss, side) => {\n        let keys;\n        if (iss.code === \"unrecognized_keys\" && !iss.path?.length) {\n            unrecIssue ?? (unrecIssue = iss);\n            keys = iss.keys;\n        }\n        else if (iss.code === \"invalid_key\" && iss.origin === \"record\" && iss.path?.length === 1) {\n            const k = String(iss.path[0]);\n            if (!keyIssues.has(k))\n                keyIssues.set(k, iss);\n            keys = [k];\n        }\n        else {\n            return false;\n        }\n        for (const k of keys) {\n            if (!unrecKeys.has(k))\n                unrecKeys.set(k, {});\n            unrecKeys.get(k)[side] = true;\n        }\n        return true;\n    };\n    for (const iss of left.issues) {\n        if (!collect(iss, \"l\"))\n            result.issues.push(iss);\n    }\n    for (const iss of right.issues) {\n        if (!collect(iss, \"r\"))\n            result.issues.push(iss);\n    }\n    // Report only keys rejected by BOTH sides\n    const bothKeys = [...unrecKeys].filter(([, f]) => f.l && f.r).map(([k]) => k);\n    if (bothKeys.length) {\n        const aggregated = unrecIssue ? bothKeys.filter((k) => unrecIssue.keys.includes(k)) : [];\n        if (aggregated.length)\n            result.issues.push({ ...unrecIssue, keys: aggregated });\n        for (const k of bothKeys) {\n            if (!aggregated.includes(k) && keyIssues.has(k))\n                result.issues.push(keyIssues.get(k));\n        }\n    }\n    const merged = mergeValues(left.value, right.value);\n    if (!merged.valid) {\n        if (util.aborted(result))\n            return result;\n        throw new Error(`Unmergable intersection. Error path: ` + `${JSON.stringify(merged.mergeErrorPath)}`);\n    }\n    result.value = merged.data;\n    return result;\n}")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                def value_64():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_162edce581(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_64()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_162edce581, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_162edce581), (state, ))
                value_65 = _roots.keep(value_64())
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_58, value_59, value_60, value_61, value_62, value_63, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                with _roots.heap.scope_context:
                    try:
                        value_71 = local_t2p_l4549_5b9e5e7599_0.get()
                        value_72 = _Cell(value_71)
                        value_73 = local_t2p_l4559_501bc7d8f3_30
                        value_74 = _Cell(value_73)
                        value_75 = local_t2p_l4564_fbad4fa3b9_52
                        value_76 = _Cell(value_75)
                        value_77 = _Vector([value_72, value_74, value_76], 3)
                        local_t2p_l4565_ca4eaa76d3_77 = _roots.bind(_Cell(value_77))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l4565_ca4eaa76d3_77)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("handleIntersectionResults")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_68, value_70, value_81, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                raise _Return(value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_85)
                raise _Return(value_85)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_235242690d = False
def fn____npm_cache_packages_e149b34141797f1bdf_235242690d(state, local_t2p_l4765_50a1fab8c4_0, local_t2p_l4766_0d75e8f860_1, local_t2p_l4767_488ff1d5f4_2, local_t2p_l4768_8517143f58_3, local_t2p_l4769_48bb153985_4, local_t2p_l4770_d7f557a777_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_235242690d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_235242690d, unit_232313f05355, unit_31bab27ef392, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_235242690d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_235242690d = True
    with state._heap.frame(state, (local_t2p_l4765_50a1fab8c4_0, local_t2p_l4766_0d75e8f860_1, local_t2p_l4767_488ff1d5f4_2, local_t2p_l4768_8517143f58_3, local_t2p_l4769_48bb153985_4, local_t2p_l4770_d7f557a777_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:65155")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("handleTupleResult")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(3.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function handleTupleResult(result, final, index) {\n    if (result.issues.length) {\n        final.issues.push(...util.prefixIssues(index, result.issues));\n    }\n    final.value[index] = result.value;\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e913b0cb66(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e913b0cb66, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e913b0cb66), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l4770_d7f557a777_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4765_50a1fab8c4_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l4766_0d75e8f860_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _roots.keep(_Vector([value_21, value_23, value_27], 3))
                        local_t2p_l4771_8eb2e40015_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l4771_8eb2e40015_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("handleTupleResult")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd(state, local_t2p_l4922_3bfecc21d5_0, local_t2p_l4923_52275c4bb4_1, local_t2p_l4924_168fe7ee09_2, local_t2p_l4925_7363992440_3, local_t2p_l4926_5fafe6abbf_4, local_t2p_l4927_f8a32331a2_5, local_t2p_l4928_c37911db75_6, local_t2p_l4929_646c74d494_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd = True
    with state._heap.frame(state, (local_t2p_l4922_3bfecc21d5_0, local_t2p_l4923_52275c4bb4_1, local_t2p_l4924_168fe7ee09_2, local_t2p_l4925_7363992440_3, local_t2p_l4926_5fafe6abbf_4, local_t2p_l4927_f8a32331a2_5, local_t2p_l4928_c37911db75_6, local_t2p_l4929_646c74d494_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4922_3bfecc21d5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4923_52275c4bb4_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4924_168fe7ee09_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4925_7363992440_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4929_646c74d494_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4926_5fafe6abbf_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4927_f8a32331a2_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4929_646c74d494_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4929_646c74d494_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_b4f5c14f23(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_642e35d50e = False
def fn____npm_cache_packages_e149b34141797f1bdf_642e35d50e(state, local_t2p_l5032_f0e87d3d1b_0, local_t2p_l5033_b3990c8571_1, local_t2p_l5034_edf2a2c54a_2, local_t2p_l5035_1ccbef3d73_3, local_t2p_l5036_d34e0a64ff_4, local_t2p_l5037_db2f8a59b8_5, local_t2p_l5038_dccd5839aa_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_642e35d50e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_642e35d50e, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_642e35d50e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_642e35d50e = True
    with state._heap.frame(state, (local_t2p_l5032_f0e87d3d1b_0, local_t2p_l5033_b3990c8571_1, local_t2p_l5034_edf2a2c54a_2, local_t2p_l5035_1ccbef3d73_3, local_t2p_l5036_d34e0a64ff_4, local_t2p_l5037_db2f8a59b8_5, local_t2p_l5038_dccd5839aa_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5032_f0e87d3d1b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5033_b3990c8571_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5034_edf2a2c54a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5038_dccd5839aa_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5035_1ccbef3d73_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5036_d34e0a64ff_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5038_dccd5839aa_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_4a411b23a9(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_06d72c9b70 = False
def fn____npm_cache_packages_e149b34141797f1bdf_06d72c9b70(state, local_t2p_l5692_1eca995688_0, local_t2p_l5693_1a414fd1ba_1, local_t2p_l5694_929d392ebe_2, local_t2p_l5695_28185f861b_3, local_t2p_l5696_25b5074c37_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_06d72c9b70"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_06d72c9b70, unit_15117e683c2d, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_06d72c9b70:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_06d72c9b70 = True
    with state._heap.frame(state, (local_t2p_l5692_1eca995688_0, local_t2p_l5693_1a414fd1ba_1, local_t2p_l5694_929d392ebe_2, local_t2p_l5695_28185f861b_3, local_t2p_l5696_25b5074c37_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("values")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5697_6d2f47382c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5697_6d2f47382c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("valuesSet")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l5698_d765509f8d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l5698_d765509f8d_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l5699_6496c75c76_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l5699_6496c75c76_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5699_6496c75c76_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "init"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l5700_b4e22f7270_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l5700_b4e22f7270_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l5699_6496c75c76_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l5700_b4e22f7270_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l5701_43eb4c84ec_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l5701_43eb4c84ec_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l5701_43eb4c84ec_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l5699_6496c75c76_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l5700_b4e22f7270_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        try:
                            value_38 = local_t2p_l5695_28185f861b_3.get()
                            value_39 = _Cell(value_38)
                            value_40 = local_t2p_l5696_25b5074c37_4.get()
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_39, value_41], 2)
                            local_t2p_l5702_aa96e3c658_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l5702_aa96e3c658_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l5697_6d2f47382c_8
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l5703_0a87af5bfa_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l5703_0a87af5bfa_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l5703_0a87af5bfa_53
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "getEnumValues"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l5704_ff0bec69b6_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l5704_ff0bec69b6_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l5703_0a87af5bfa_53
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l5704_ff0bec69b6_60
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l5705_9e113a328d_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l5705_9e113a328d_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = local_t2p_l5705_9e113a328d_66
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l5703_0a87af5bfa_53
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l5704_ff0bec69b6_60
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_74 = local_t2p_l5696_25b5074c37_4.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell("entries")
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _roots.keep(_Vector([value_78], 1))
                            local_t2p_l5706_a3cef51d18_79 = _roots.bind(_Cell(value_79))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = _roots.keep(local_t2p_l5706_a3cef51d18_79)
                        value_82 = value_81
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l5698_d765509f8d_12
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("Set")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(True)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_90, value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l5697_6d2f47382c_8
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _roots.keep(_Vector([value_97], 1))
                        local_t2p_l5707_5952b5e6c6_98 = _roots.bind(_Cell(value_98))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = _roots.keep(local_t2p_l5707_5952b5e6c6_98)
                    value_101 = value_100
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_93, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_106 = local_t2p_l5695_28185f861b_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("_zod")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        local_t2p_l5708_0d2d887909_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l5708_0d2d887909_109)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_111 = "values"
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                        local_t2p_l5709_7c36833eb2_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l5709_7c36833eb2_112)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_114 = local_t2p_l5698_d765509f8d_12
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                            _stmt_stack[-1].append(value_116)
                            local_t2p_l5710_264ebe51c0_116 = value_116
                            _roots.scopes[-1].append(local_t2p_l5710_264ebe51c0_116)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_118 = local_t2p_l5708_0d2d887909_109
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = local_t2p_l5709_7c36833eb2_112
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l5710_264ebe51c0_116
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(True)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_119, value_121, value_123, value_124)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_126 = local_t2p_l5710_264ebe51c0_116
                        value_127 = value_126
                    value_128 = _roots.keep(value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_129 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_130)
                        _stmt_stack[-1].append(value_131)
                        local_t2p_l5711_aabfa5fbd2_131 = value_131
                        _roots.scopes[-1].append(local_t2p_l5711_aabfa5fbd2_131)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l5711_aabfa5fbd2_131
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = "defineLazyInternal"
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_134, value_137)
                        _stmt_stack[-1].append(value_138)
                        local_t2p_l5712_514c91c256_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l5712_514c91c256_138)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_140 = local_t2p_l5711_aabfa5fbd2_131
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l5712_514c91c256_138
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_141, value_143)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l5713_ae3dfc2928_144 = value_144
                        _roots.scopes[-1].append(local_t2p_l5713_ae3dfc2928_144)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_146 = local_t2p_l5713_ae3dfc2928_144
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = local_t2p_l5711_aabfa5fbd2_131
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l5712_514c91c256_138
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_152 = local_t2p_l5695_28185f861b_3.get()
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = "pattern"
                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell("")
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(1.0)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell("(zod) => {\n        const patternValues = util.getEnumValues(zod.def.entries).filter((k) => util.propertyKeyTypes.has(typeof k));\n        // unmatchable fallback, RE2-safe: an empty alternation would compile to /^()$/, which matches \"\"\n        return new RegExp(patternValues.length ? `^(${patternValues.map((o) => util.escapeRegex(o.toString())).join(\"|\")})$` : \"^[^\\\\s\\\\S]$\");\n    }")
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(False)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(True)
                            _stmt_stack[-1].append(value_161)
                            def value_162():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_162()
                                return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a), (state, ))
                            value_163 = _roots.keep(value_162())
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_157, value_158, value_159, value_160, value_161, value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _roots.keep(_Vector([value_153, value_156, value_166], 3))
                            local_t2p_l5714_ab25d09066_167 = _roots.bind(_Cell(value_167))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_169 = _roots.keep(local_t2p_l5714_ab25d09066_167)
                        value_170 = value_169
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_147, value_149, value_151, value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = value_172
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_174 = local_t2p_l5695_28185f861b_3.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("_zod")
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_175, value_176)
                        _stmt_stack[-1].append(value_177)
                        local_t2p_l5715_6357fedf31_177 = value_177
                        _roots.scopes[-1].append(local_t2p_l5715_6357fedf31_177)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_179 = "parse"
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                        local_t2p_l5716_d6ddb3ae01_180 = value_180
                        _roots.scopes[-1].append(local_t2p_l5716_d6ddb3ae01_180)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_182 = _Cell("")
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(2.0)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell("(payload, _ctx) => {\n        const input = payload.value;\n        if (valuesSet.has(input)) {\n            return payload;\n        }\n        payload.issues.push({\n            code: \"invalid_value\",\n            values,\n            input,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(False)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(True)
                            _stmt_stack[-1].append(value_186)
                            value_187 = local_t2p_l5695_28185f861b_3.get()
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = local_t2p_l5697_6d2f47382c_8
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = local_t2p_l5698_d765509f8d_12
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            def value_193(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_194 = capture0.get()
                                    value_195 = _storage._copy_e18b50ad06c684(value_194, True)
                                    value_196 = _Cell(value_195)
                                    value_197 = capture1.get()
                                    value_198 = _Cell(value_197)
                                    value_199 = capture2.get()
                                    value_200 = _Cell(value_199)
                                    return value_193(value_196, value_198, value_200)
                                return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da), (state, capture0, capture1, capture2,))
                            value_201 = _roots.keep(value_193(value_188, value_190, value_192))
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_182, value_183, value_184, value_185, value_186, value_202)
                            _stmt_stack[-1].append(value_203)
                            local_t2p_l5717_64dff0aa67_203 = value_203
                            _roots.scopes[-1].append(local_t2p_l5717_64dff0aa67_203)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_205 = local_t2p_l5715_6357fedf31_177
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = local_t2p_l5716_d6ddb3ae01_180
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = local_t2p_l5717_64dff0aa67_203
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = _Cell(True)
                            _stmt_stack[-1].append(value_211)
                            value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_206, value_208, value_210, value_211)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_213 = local_t2p_l5717_64dff0aa67_203
                        value_214 = value_213
                    value_215 = _roots.keep(value_214)
            except (_Return, _Thrown) as _stmt_error:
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
                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_216)
                return value_216
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b3c58f8d84 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b3c58f8d84(state, local_t2p_l6104_59e48dd201_0, local_t2p_l6105_ef1730b1a7_1, local_t2p_l6106_d5cad558db_2, local_t2p_l6107_f745e00cbb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b3c58f8d84"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3c58f8d84, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3c58f8d84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3c58f8d84 = True
    with state._heap.frame(state, (local_t2p_l6104_59e48dd201_0, local_t2p_l6105_ef1730b1a7_1, local_t2p_l6106_d5cad558db_2, local_t2p_l6107_f745e00cbb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6107_f745e00cbb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("values")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    value_21 = _Cell("Set")
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(True)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = _Vector([], 0)
                                    local_t2p_l6108_532e53e20a_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = _roots.keep(local_t2p_l6108_532e53e20a_25)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l6107_f745e00cbb_3.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("def")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell("innerType")
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("values")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_28, value_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l6108_532e53e20a_25.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = value_44.capacity
                                    try:
                                        value_44.cells.append(_Cell(value_45))
                                        value_47 = len(value_44.cells)
                                        value_44.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                                        if value_44.capacity != value_46:
                                            value_44.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = _roots.keep(local_t2p_l6108_532e53e20a_25)
                                value_49 = value_48
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _roots.keep(_Vector([value_52], 1))
                            local_t2p_l6109_7099d6f3b3_53 = _roots.bind(_Cell(value_53))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l6109_7099d6f3b3_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_24, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_20 = value_58
                else:
                    value_59 = _Cell("undefined")
                    _stmt_stack[-1].append(value_59)
                    value_60 = _Cell(True)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_59, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_20 = value_61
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7e45a41ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7e45a41ef(state, local_t2p_l6129_90745b1952_0, local_t2p_l6130_6bbd1b356a_1, local_t2p_l6131_e797520f16_2, local_t2p_l6132_2e847be85a_3, local_t2p_l6133_f25b126621_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7e45a41ef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7e45a41ef, unit_2128f912f635, unit_27fa1200fdb8, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b2f09dbb9d56, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7e45a41ef:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7e45a41ef = True
    with state._heap.frame(state, (local_t2p_l6129_90745b1952_0, local_t2p_l6130_6bbd1b356a_1, local_t2p_l6131_e797520f16_2, local_t2p_l6132_2e847be85a_3, local_t2p_l6133_f25b126621_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l6134_0ea9d4dae4_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l6134_0ea9d4dae4_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l6134_0ea9d4dae4_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l6135_be89ff6d00_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l6135_be89ff6d00_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l6134_0ea9d4dae4_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6135_be89ff6d00_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l6136_8839ec73ae_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l6136_8839ec73ae_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l6136_8839ec73ae_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6134_0ea9d4dae4_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6135_be89ff6d00_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l6132_2e847be85a_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l6133_f25b126621_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l6137_30bde66d63_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l6137_30bde66d63_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l6138_726edc6a14_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l6138_726edc6a14_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l6138_726edc6a14_43
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = "defineLazyInternal"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l6139_496764b635_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l6139_496764b635_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l6138_726edc6a14_43
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l6139_496764b635_50
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l6140_9034f1c8bf_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l6140_9034f1c8bf_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = local_t2p_l6140_9034f1c8bf_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l6138_726edc6a14_43
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l6139_496764b635_50
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l6132_2e847be85a_3.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = "optin"
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(1.0)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("(zod) => zod.def.innerType._zod.optin")
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(False)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(True)
                            _stmt_stack[-1].append(value_73)
                            def value_74():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_724f2c56fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_74()
                                return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_724f2c56fc, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_724f2c56fc), (state, ))
                            value_75 = _roots.keep(value_74())
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _roots.keep(_Vector([value_65, value_68, value_78], 3))
                            local_t2p_l6141_8294ea3e96_79 = _roots.bind(_Cell(value_79))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = _roots.keep(local_t2p_l6141_8294ea3e96_79)
                        value_82 = value_81
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = value_84
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_86 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l6142_740035605e_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l6142_740035605e_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l6142_740035605e_88
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = "defineLazyInternal"
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_91, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l6143_c49a7a2b54_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l6143_c49a7a2b54_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l6142_740035605e_88
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = local_t2p_l6143_c49a7a2b54_95
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_98, value_100)
                        _stmt_stack[-1].append(value_101)
                        local_t2p_l6144_9758b0dc8d_101 = value_101
                        _roots.scopes[-1].append(local_t2p_l6144_9758b0dc8d_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = local_t2p_l6144_9758b0dc8d_101
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = local_t2p_l6142_740035605e_88
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = local_t2p_l6143_c49a7a2b54_95
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l6132_2e847be85a_3.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = "optout"
                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell("")
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(1.0)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell("(zod) => zod.def.innerType._zod.optout")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(False)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(True)
                            _stmt_stack[-1].append(value_118)
                            def value_119():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_7d833a5891(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_119()
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_7d833a5891, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_7d833a5891), (state, ))
                            value_120 = _roots.keep(value_119())
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_114, value_115, value_116, value_117, value_118, value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _roots.keep(_Vector([value_110, value_113, value_123], 3))
                            local_t2p_l6145_405c2e9d8b_124 = _roots.bind(_Cell(value_124))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_126 = _roots.keep(local_t2p_l6145_405c2e9d8b_124)
                        value_127 = value_126
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_104, value_106, value_108, value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = value_129
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_131 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l6146_6df6ed4476_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l6146_6df6ed4476_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l6146_6df6ed4476_133
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = "defineLazyInternal"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_136, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l6147_f02439ded9_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l6147_f02439ded9_140)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l6146_6df6ed4476_133
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l6147_f02439ded9_140
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_143, value_145)
                        _stmt_stack[-1].append(value_146)
                        local_t2p_l6148_1e22ae0579_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l6148_1e22ae0579_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_148 = local_t2p_l6148_1e22ae0579_146
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l6146_6df6ed4476_133
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l6147_f02439ded9_140
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_154 = local_t2p_l6132_2e847be85a_3.get()
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = "pattern"
                            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell("")
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(1.0)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell("(zod) => {\n        const pattern = zod.def.innerType._zod.pattern;\n        return pattern ? new RegExp(`^(${util.cleanRegex(pattern.source)}|null)$`) : undefined;\n    }")
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(False)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(True)
                            _stmt_stack[-1].append(value_163)
                            def value_164():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_232be39c13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_164()
                                return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_232be39c13, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_232be39c13), (state, ))
                            value_165 = _roots.keep(value_164())
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_159, value_160, value_161, value_162, value_163, value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _roots.keep(_Vector([value_155, value_158, value_168], 3))
                            local_t2p_l6149_ff32776877_169 = _roots.bind(_Cell(value_169))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_171 = _roots.keep(local_t2p_l6149_ff32776877_169)
                        value_172 = value_171
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_149, value_151, value_153, value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = value_174
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_176 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_177)
                        _stmt_stack[-1].append(value_178)
                        local_t2p_l6150_0d596886d7_178 = value_178
                        _roots.scopes[-1].append(local_t2p_l6150_0d596886d7_178)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_180 = local_t2p_l6150_0d596886d7_178
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = "defineLazyInternal"
                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_181, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l6151_4806f7bfc0_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l6151_4806f7bfc0_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_187 = local_t2p_l6150_0d596886d7_178
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = local_t2p_l6151_4806f7bfc0_185
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_188, value_190)
                        _stmt_stack[-1].append(value_191)
                        local_t2p_l6152_3316fbe0cf_191 = value_191
                        _roots.scopes[-1].append(local_t2p_l6152_3316fbe0cf_191)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_193 = local_t2p_l6152_3316fbe0cf_191
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    value_195 = local_t2p_l6150_0d596886d7_178
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = local_t2p_l6151_4806f7bfc0_185
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_199 = local_t2p_l6132_2e847be85a_3.get()
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = "values"
                            value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell("")
                            _stmt_stack[-1].append(value_204)
                            value_205 = _Cell(1.0)
                            _stmt_stack[-1].append(value_205)
                            value_206 = _Cell("(zod) => {\n        return zod.def.innerType._zod.values ? new Set([...zod.def.innerType._zod.values, null]) : undefined;\n    }")
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(False)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(True)
                            _stmt_stack[-1].append(value_208)
                            def value_209():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_209()
                                return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3), (state, ))
                            value_210 = _roots.keep(value_209())
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_204, value_205, value_206, value_207, value_208, value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = _roots.keep(_Vector([value_200, value_203, value_213], 3))
                            local_t2p_l6153_b6a48bd946_214 = _roots.bind(_Cell(value_214))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_216 = _roots.keep(local_t2p_l6153_b6a48bd946_214)
                        value_217 = value_216
                    value_218 = _Cell(value_217)
                    _stmt_stack[-1].append(value_218)
                    value_219 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_194, value_196, value_198, value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = value_219
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_221 = local_t2p_l6132_2e847be85a_3.get()
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("_zod")
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l6154_5f0abb6298_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l6154_5f0abb6298_224)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_226 = "parse"
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                        local_t2p_l6155_e420e972f6_227 = value_227
                        _roots.scopes[-1].append(local_t2p_l6155_e420e972f6_227)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_229 = _Cell("")
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(2.0)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell("(payload, ctx) => {\n        // Forward direction (decode): allow null to pass through\n        if (payload.value === null)\n            return payload;\n        return def.innerType._zod.run(payload, ctx);\n    }")
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(False)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(True)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l6133_f25b126621_4.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            def value_236(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_019cb14267(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_237 = capture0.get()
                                    value_238 = _storage._copy_e18b50ad06c684(value_237, True)
                                    value_239 = _Cell(value_238)
                                    return value_236(value_239)
                                return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_019cb14267, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_019cb14267), (state, capture0,))
                            value_240 = _roots.keep(value_236(value_235))
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_229, value_230, value_231, value_232, value_233, value_241)
                            _stmt_stack[-1].append(value_242)
                            local_t2p_l6156_68183f923e_242 = value_242
                            _roots.scopes[-1].append(local_t2p_l6156_68183f923e_242)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_244 = local_t2p_l6154_5f0abb6298_224
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = local_t2p_l6155_e420e972f6_227
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l6156_68183f923e_242
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(True)
                            _stmt_stack[-1].append(value_250)
                            value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_245, value_247, value_249, value_250)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_252 = local_t2p_l6156_68183f923e_242
                        value_253 = value_252
                    value_254 = _roots.keep(value_253)
            except (_Return, _Thrown) as _stmt_error:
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
                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_255)
                return value_255
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8bb2fab2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd8bb2fab2(state, local_t2p_l6235_1dcd85f26c_0, local_t2p_l6236_08bc91a1e9_1, local_t2p_l6237_abbfd0bd7d_2, local_t2p_l6238_639404409c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd8bb2fab2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8bb2fab2, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8bb2fab2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8bb2fab2 = True
    with state._heap.frame(state, (local_t2p_l6235_1dcd85f26c_0, local_t2p_l6236_08bc91a1e9_1, local_t2p_l6237_abbfd0bd7d_2, local_t2p_l6238_639404409c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6238_639404409c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("values")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dfb9c479c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dfb9c479c0(state, local_t2p_l6724_df1064e9cd_0, local_t2p_l6725_119bd5e578_1, local_t2p_l6726_237bcb7ee3_2, local_t2p_l6727_76c29c5e5e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dfb9c479c0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfb9c479c0, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfb9c479c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfb9c479c0 = True
    with state._heap.frame(state, (local_t2p_l6724_df1064e9cd_0, local_t2p_l6725_119bd5e578_1, local_t2p_l6726_237bcb7ee3_2, local_t2p_l6727_76c29c5e5e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6727_76c29c5e5e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("out")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("optout")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_720a7762ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_720a7762ba(state, local_t2p_l6751_1a5c157016_0, local_t2p_l6752_1051302985_1, local_t2p_l6753_6f8e0d3010_2, local_t2p_l6754_af8fa73282_3, local_t2p_l6755_87a33d382b_4, local_t2p_l6756_399261f4da_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_720a7762ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_720a7762ba, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_720a7762ba:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_720a7762ba = True
    with state._heap.frame(state, (local_t2p_l6751_1a5c157016_0, local_t2p_l6752_1051302985_1, local_t2p_l6753_6f8e0d3010_2, local_t2p_l6754_af8fa73282_3, local_t2p_l6755_87a33d382b_4, local_t2p_l6756_399261f4da_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6751_1a5c157016_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6752_1051302985_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6756_399261f4da_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6753_6f8e0d3010_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6754_af8fa73282_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6756_399261f4da_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_2954525fd6(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d = False
def fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d(state, local_t2p_l6835_b282450e60_0, local_t2p_l6836_b59aacb286_1, local_t2p_l6837_2e3117e447_2, local_t2p_l6838_d01bb9bb8c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d = True
    with state._heap.frame(state, (local_t2p_l6835_b282450e60_0, local_t2p_l6836_b59aacb286_1, local_t2p_l6837_2e3117e447_2, local_t2p_l6838_d01bb9bb8c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6836_b59aacb286_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6838_d01bb9bb8c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6835_b282450e60_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6838_d01bb9bb8c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6838_d01bb9bb8c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6838_d01bb9bb8c_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l6838_d01bb9bb8c_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_0101d65085(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ecfbf9b64 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ecfbf9b64(state, local_t2p_l6890_5a083e9aba_0, local_t2p_l6891_45b0384eab_1, local_t2p_l6892_c1c3b51dd3_2, local_t2p_l6893_048f582952_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ecfbf9b64"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ecfbf9b64, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ecfbf9b64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ecfbf9b64 = True
    with state._heap.frame(state, (local_t2p_l6890_5a083e9aba_0, local_t2p_l6891_45b0384eab_1, local_t2p_l6892_c1c3b51dd3_2, local_t2p_l6893_048f582952_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6893_048f582952_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("values")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a30aed883f = False
def fn____npm_cache_packages_e149b34141797f1bdf_a30aed883f(state, local_t2p_l6942_a77d90166b_0, local_t2p_l6943_cc4eaef3e8_1, local_t2p_l6944_02a6daef81_2, local_t2p_l6945_c5bc2759b8_3, local_t2p_l6946_6f4cff8fc8_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a30aed883f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a30aed883f, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a30aed883f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a30aed883f = True
    with state._heap.frame(state, (local_t2p_l6942_a77d90166b_0, local_t2p_l6943_cc4eaef3e8_1, local_t2p_l6944_02a6daef81_2, local_t2p_l6945_c5bc2759b8_3, local_t2p_l6946_6f4cff8fc8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6942_a77d90166b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6946_6f4cff8fc8_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6943_cc4eaef3e8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6944_02a6daef81_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6946_6f4cff8fc8_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6946_6f4cff8fc8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_43a4701ebe(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e989b513a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e989b513a6(state, local_t2p_l7499_90ac5ddc4b_0, local_t2p_l7500_31a52f369e_1, local_t2p_l7501_8d6e1c5208_2, local_t2p_l7502_56d5feb200_3, local_t2p_l7503_64827ea7bb_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e989b513a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e989b513a6, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e989b513a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e989b513a6 = True
    with state._heap.frame(state, (local_t2p_l7499_90ac5ddc4b_0, local_t2p_l7500_31a52f369e_1, local_t2p_l7501_8d6e1c5208_2, local_t2p_l7502_56d5feb200_3, local_t2p_l7503_64827ea7bb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l7502_56d5feb200_3.get()
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a50c2af9e0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_642e6e5b20.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f, unit_15117e683c2d, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d82465e7f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10278")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("urlProtocolOk")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function urlProtocolOk(url, protocol) {\n    protocol.lastIndex = 0;\n    return protocol.test(url.protocol.endsWith(\":\") ? url.protocol.slice(0, -1) : url.protocol);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1f944884e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_cde456ddac.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d70673eb = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c6cd14a3df.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce14d30b84 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a759fb975a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e226587ac = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_db4638560f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c7c3140992 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3f4292cd58.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a = False
def fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a, unit_6b0841f9b1e1, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dacb41a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:51972")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("getDiscriminatedOption")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function getDiscriminatedOption(union, value) {\n    const internals = union._zod;\n    let map = internals.bag.optionsMap;\n    if (!map) {\n        map = discriminatorMap(internals.def);\n        internals.bag.optionsMap = map;\n    }\n    const option = map.get(value);\n    if (option === null)\n        throw new Error(`Ambiguous discriminator value \"${String(value)}\"`);\n    return option;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_a436f6c8cf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_a436f6c8cf, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_a436f6c8cf), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be = False
def fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a90fd2be = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d33af61a95.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51 = False
def fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_760c7a2f51 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a959c19bd8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_331424b3ad = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_92a1a9e644.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a338884e30 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a338884e30(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a338884e30"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a338884e30, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a338884e30:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a338884e30 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodKSUID")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04657c2033 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04657c2033(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04657c2033"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04657c2033, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04657c2033:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04657c2033 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodIBAN")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_32a4b3d0de = False
def fn____npm_cache_packages_e149b34141797f1bdf_32a4b3d0de(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32a4b3d0de"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32a4b3d0de, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32a4b3d0de:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32a4b3d0de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodNull")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b396f908c1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b396f908c1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b396f908c1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b396f908c1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b396f908c1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b396f908c1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodObjectJIT")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b08462948a = False
def fn____npm_cache_packages_e149b34141797f1bdf_b08462948a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b08462948a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b08462948a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b08462948a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b08462948a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodMap")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9d2e5365c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9d2e5365c0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9d2e5365c0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d2e5365c0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d2e5365c0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d2e5365c0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodSuccess")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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
