# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40, unit_4d89f1d7a209, unit_73e301235121, unit_a0a667bbea49, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40 = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l134_a802cd0be7_3.get()
                        local_t2p_l135_096085a258_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l135_096085a258_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l135_096085a258_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        with _roots.heap.scope_context:
                            try:
                                value_11 = _Vector([], 0)
                                local_t2p_l136_ae846fa7aa_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l136_ae846fa7aa_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_10 = value_16
                    else:
                        value_17 = local_t2p_l135_096085a258_5
                        value_10 = value_17
                    value_18 = _roots.keep(value_10)
                local_t2p_l137_81d478ef98_18 = value_18
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = local_t2p_l137_81d478ef98_18
                        local_t2p_l138_ca7e7b6362_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_20)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l138_ca7e7b6362_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "map"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l139_5521bc3a57_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l138_ca7e7b6362_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l139_5521bc3a57_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l140_e536a2cffc_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l140_e536a2cffc_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l138_ca7e7b6362_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l139_5521bc3a57_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = _Cell("")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(1.0)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("")
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(True)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l131_8161343142_0.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            def value_48(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_49 = capture0.get()
                                    value_50 = _Cell(value_49)
                                    return value_48(value_50)
                                return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48), (state, capture0,))
                            value_51 = _roots.keep(value_48(value_47))
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_41, value_42, value_43, value_44, value_45, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_54], 1))
                            local_t2p_l141_870182163f_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l141_870182163f_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, local_t2p_l185_cf50a3ed13_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0, unit_4d89f1d7a209, unit_5af20307eeeb, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0 = True
    with state._heap.frame(state, (local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, local_t2p_l185_cf50a3ed13_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l183_c8ce4b4dfb_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l182_cadb927072_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = "invalid config:\n"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_13 = local_t2p_l184_b59a86a168_3.get()
                                        local_t2p_l186_9ff616a9ae_13 = value_13
                                        _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_13)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_15 = local_t2p_l186_9ff616a9ae_13
                                        value_16 = _Cell(value_15)
                                        _stmt_stack[-1].append(value_16)
                                        value_17 = "map"
                                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                                        _stmt_stack[-1].append(value_20)
                                        local_t2p_l187_a8ac76b31e_20 = value_20
                                        _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_20)
                                    with _roots.heap.statement_context:
                                        value_22 = local_t2p_l186_9ff616a9ae_13
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = local_t2p_l187_a8ac76b31e_20
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                                        _stmt_stack[-1].append(value_26)
                                        local_t2p_l188_42f5e9db0d_26 = value_26
                                        _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_26)
                                    value_28 = local_t2p_l188_42f5e9db0d_26
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l186_9ff616a9ae_13
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l187_a8ac76b31e_20
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_34 = _Cell("")
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = _Cell("")
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = _Cell(False)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell(True)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = local_t2p_l181_d33c509333_0.get()
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            def value_41(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_42 = capture0.get()
                                                    value_43 = _Cell(value_42)
                                                    return value_41(value_43)
                                                return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c), (state, capture0,))
                                            value_44 = _roots.keep(value_41(value_40))
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_34, value_35, value_36, value_37, value_38, value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _roots.keep(_Vector([value_47], 1))
                                            local_t2p_l189_8a5c294126_48 = _roots.bind(_Cell(value_48))
                                        value_50 = _roots.keep(local_t2p_l189_8a5c294126_48)
                                        value_51 = value_50
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = value_53
                                local_t2p_l190_f685e4f0ec_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_54)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l190_f685e4f0ec_54
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = "join"
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l191_cb775d94fb_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l190_f685e4f0ec_54
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l191_cb775d94fb_61
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l192_b4c235048b_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l192_b4c235048b_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l192_b4c235048b_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l190_f685e4f0ec_54
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l191_cb775d94fb_61
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                try:
                                    value_75 = "\n"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    value_77 = _Cell(value_76)
                                    value_78 = _Vector([value_77], 1)
                                    local_t2p_l193_447a231ebb_78 = _roots.bind(_Cell(value_78))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_80 = _roots.keep(local_t2p_l193_447a231ebb_78)
                                value_81 = value_80
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_12, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _roots.keep(_Vector([value_87], 1))
                        local_t2p_l194_cfeac37c04_88 = _roots.bind(_Cell(value_88))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = _roots.keep(local_t2p_l194_cfeac37c04_88)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l185_cf50a3ed13_4.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5(state, value_7, value_9, value_92, value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l182_cadb927072_1.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("issues")
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l184_b59a86a168_3.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_97, value_98, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l182_cadb927072_1.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("name")
                _stmt_stack[-1].append(value_104)
                value_105 = "ValidationError"
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_103, value_104, value_107)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a = True
    with state._heap.frame(state, (local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l259_a965fa378c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("state")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = 2.0
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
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
            try:
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c, unit_a0a667bbea49
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c = True
    with state._heap.frame(state, (local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l270_e75ef8568a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l271_bf8de92c10_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3, local_t2p_l449_a4336b834a_4, local_t2p_l450_ac16e4845a_5, local_t2p_l451_be64301109_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa = True
    with state._heap.frame(state, (local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3, local_t2p_l449_a4336b834a_4, local_t2p_l450_ac16e4845a_5, local_t2p_l451_be64301109_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l451_be64301109_6.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5, local_t2p_l458_738c2d6f83_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b, unit_978244ecfe9e, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b = True
    with state._heap.frame(state, (local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5, local_t2p_l458_738c2d6f83_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l458_738c2d6f83_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l458_738c2d6f83_6.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l452_bb5b1c697e_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l453_89415d9cf4_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l454_5c168e2a85_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l455_0676711305_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l456_b9221b7e47_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l457_5c93c63624_5.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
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
                                value_37 = _Cell(value_36)
                                value_38 = capture4.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture5.get()
                                value_41 = _Cell(value_40)
                                return value_27(value_30, value_32, value_35, value_37, value_39, value_41)
                            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_42 = _roots.keep(value_27(value_16, value_18, value_20, value_22, value_24, value_26))
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l458_738c2d6f83_6.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l452_bb5b1c697e_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l453_89415d9cf4_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l454_5c168e2a85_2.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l455_0676711305_3.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l456_b9221b7e47_4.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l457_5c93c63624_5.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                                value_67 = _Cell(value_66)
                                value_68 = capture3.get()
                                value_69 = _Cell(value_68)
                                value_70 = capture4.get()
                                value_71 = _Cell(value_70)
                                value_72 = capture5.get()
                                value_73 = _Cell(value_72)
                                return value_59(value_62, value_64, value_67, value_69, value_71, value_73)
                            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_74 = _roots.keep(value_59(value_48, value_50, value_52, value_54, value_56, value_58))
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_75)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b(state, local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l610_8fcb7e5587_4, local_t2p_l611_023b6f0a0f_5, local_t2p_l612_762577214f_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b, unit_232313f05355, unit_2f3b6f3333d2, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b = True
    with state._heap.frame(state, (local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l610_8fcb7e5587_4, local_t2p_l611_023b6f0a0f_5, local_t2p_l612_762577214f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("task")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l613_d8b1291d46_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l608_0813a5c274_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l609_8eb6f84026_3.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        raise _Return(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        try:
                            value_20 = True
                            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                            local_t2p_l614_a15f3c9119_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l614_a15f3c9119_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l608_0813a5c274_2.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l614_a15f3c9119_21
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_24, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = local_t2p_l614_a15f3c9119_21
                        value_29 = value_28
                    value_30 = _roots.keep(value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l613_d8b1291d46_10.get()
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l607_d1388aeabe_1.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l615_35d3ad9da5_38 = value_38
                                        _roots.scopes[-1].append(local_t2p_l615_35d3ad9da5_38)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_40 = local_t2p_l615_35d3ad9da5_38
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = "splice"
                                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        local_t2p_l616_95e6760c10_45 = value_45
                                        _roots.scopes[-1].append(local_t2p_l616_95e6760c10_45)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_47 = local_t2p_l615_35d3ad9da5_38
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l616_95e6760c10_45
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        local_t2p_l617_d121c3d9aa_51 = value_51
                                        _roots.scopes[-1].append(local_t2p_l617_d121c3d9aa_51)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = local_t2p_l617_d121c3d9aa_51
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l615_35d3ad9da5_38
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l616_95e6760c10_45
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_59 = 0.0
                                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                                            value_61 = _Cell(value_60)
                                            value_62 = _Vector([value_61], 1)
                                            local_t2p_l618_d76d2823e2_62 = _roots.bind(_Cell(value_62))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_64 = _roots.keep(local_t2p_l618_d76d2823e2_62)
                                        value_65 = value_64
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = value_67
                                local_t2p_l619_1075a75d17_68 = value_68
                                _roots.scopes[-1].append(local_t2p_l619_1075a75d17_68)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l619_1075a75d17_68
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = "reverse"
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                                _stmt_stack[-1].append(value_75)
                                local_t2p_l620_e3a4465859_75 = value_75
                                _roots.scopes[-1].append(local_t2p_l620_e3a4465859_75)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l619_1075a75d17_68
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l620_e3a4465859_75
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l621_978a7447ec_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l621_978a7447ec_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = local_t2p_l621_978a7447ec_81
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l619_1075a75d17_68
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l620_e3a4465859_75
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = _Vector([], 0)
                                    local_t2p_l622_45ac3b43a3_89 = _roots.bind(_Cell(value_89))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_91 = _roots.keep(local_t2p_l622_45ac3b43a3_89)
                                value_92 = value_91
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = value_94
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        local_t2p_l623_9ee99d117b_97 = _roots.bind(_Cell(value_97))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l623_9ee99d117b_97.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(0.0)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_100, value_101)
                        local_t2p_l624_a8286437f2_102 = value_102
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_106 = local_t2p_l624_a8286437f2_102
                                            value_107 = value_106 >= 0.0
                                            value_108 = value_107
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_108:
                                            break
                                        try:
                                            def value_109():
                                                nonlocal local_t2p_l624_a8286437f2_102
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_110 = local_t2p_l623_9ee99d117b_97.get()
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l624_a8286437f2_102
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_111, value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        local_t2p_l625_0c37b66775_114 = value_114
                                                        _roots.scopes[-1].append(local_t2p_l625_0c37b66775_114)
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l613_d8b1291d46_10.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_119)
                                                        if value_120:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_121 = local_t2p_l613_d8b1291d46_10.get()
                                                                                    _stmt_stack[-1].append(value_121)
                                                                                    value_122 = _Cell(value_121)
                                                                                    _stmt_stack[-1].append(value_122)
                                                                                    value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                                                                    _stmt_stack[-1].append(value_123)
                                                                                    local_t2p_l626_61cc1c48af_123 = value_123
                                                                                    _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_123)
                                                                                with _roots.heap.statement_context:
                                                                                    value_125 = local_t2p_l626_61cc1c48af_123
                                                                                    value_126 = _Cell(value_125)
                                                                                    _stmt_stack[-1].append(value_126)
                                                                                    value_127 = "then"
                                                                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                                                                    _stmt_stack[-1].append(value_128)
                                                                                    value_129 = _Cell(value_128)
                                                                                    _stmt_stack[-1].append(value_129)
                                                                                    value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_126, value_129)
                                                                                    _stmt_stack[-1].append(value_130)
                                                                                    local_t2p_l627_ec02110cf1_130 = value_130
                                                                                    _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_130)
                                                                                with _roots.heap.statement_context:
                                                                                    value_132 = local_t2p_l626_61cc1c48af_123
                                                                                    value_133 = _Cell(value_132)
                                                                                    _stmt_stack[-1].append(value_133)
                                                                                    value_134 = local_t2p_l627_ec02110cf1_130
                                                                                    value_135 = _Cell(value_134)
                                                                                    _stmt_stack[-1].append(value_135)
                                                                                    value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_133, value_135)
                                                                                    _stmt_stack[-1].append(value_136)
                                                                                    local_t2p_l628_7e537a3793_136 = value_136
                                                                                    _roots.scopes[-1].append(local_t2p_l628_7e537a3793_136)
                                                                                value_138 = local_t2p_l628_7e537a3793_136
                                                                                value_139 = _Cell(value_138)
                                                                                _stmt_stack[-1].append(value_139)
                                                                                value_140 = local_t2p_l626_61cc1c48af_123
                                                                                value_141 = _Cell(value_140)
                                                                                _stmt_stack[-1].append(value_141)
                                                                                value_142 = local_t2p_l627_ec02110cf1_130
                                                                                value_143 = _Cell(value_142)
                                                                                _stmt_stack[-1].append(value_143)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_144 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_144)
                                                                                        value_145 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_145)
                                                                                        value_146 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_146)
                                                                                        value_147 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_147)
                                                                                        value_148 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_148)
                                                                                        value_149 = local_t2p_l606_548bfca67e_0.get()
                                                                                        _stmt_stack[-1].append(value_149)
                                                                                        value_150 = _Cell(value_149)
                                                                                        _stmt_stack[-1].append(value_150)
                                                                                        value_151 = local_t2p_l625_0c37b66775_114
                                                                                        value_152 = _Cell(value_151)
                                                                                        _stmt_stack[-1].append(value_152)
                                                                                        def value_153(capture0, capture1):
                                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                            def clone():
                                                                                                value_154 = capture0.get()
                                                                                                value_155 = _Cell(value_154)
                                                                                                value_156 = capture1.get()
                                                                                                value_157 = _storage._copy_e18b50ad06c684(value_156, True)
                                                                                                value_158 = _Cell(value_157)
                                                                                                return value_153(value_155, value_158)
                                                                                            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03), (state, capture0, capture1,))
                                                                                        value_159 = _roots.keep(value_153(value_150, value_152))
                                                                                        value_160 = _Cell(value_159)
                                                                                        _stmt_stack[-1].append(value_160)
                                                                                        value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_144, value_145, value_146, value_147, value_148, value_160)
                                                                                        _stmt_stack[-1].append(value_161)
                                                                                        value_162 = _Cell(value_161)
                                                                                        _stmt_stack[-1].append(value_162)
                                                                                        value_163 = _roots.keep(_Vector([value_162], 1))
                                                                                        local_t2p_l629_84820646ce_163 = _roots.bind(_Cell(value_163))
                                                                                    value_165 = _roots.keep(local_t2p_l629_84820646ce_163)
                                                                                    value_166 = value_165
                                                                                value_167 = _Cell(value_166)
                                                                                _stmt_stack[-1].append(value_167)
                                                                                value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_139, value_141, value_143, value_167)
                                                                                _stmt_stack[-1].append(value_168)
                                                                                value_169 = value_168
                                                                            local_t2p_l630_3cf3c6f06c_169 = value_169
                                                                            _roots.scopes[-1].append(local_t2p_l630_3cf3c6f06c_169)
                                                                        with _roots.heap.statement_context:
                                                                            value_171 = local_t2p_l613_d8b1291d46_10.get()
                                                                            _stmt_stack[-1].append(value_171)
                                                                            value_172 = _Cell(value_171)
                                                                            _stmt_stack[-1].append(value_172)
                                                                            value_173 = local_t2p_l630_3cf3c6f06c_169
                                                                            value_174 = _Cell(value_173)
                                                                            _stmt_stack[-1].append(value_174)
                                                                            value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_172, value_174)
                                                                        value_176 = local_t2p_l630_3cf3c6f06c_169
                                                                        value_177 = value_176
                                                                    value_178 = _roots.keep(value_177)
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_179 = _Cell("result")
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_179, value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    local_t2p_l631_a651988f89_181 = value_181
                                                                    _roots.scopes[-1].append(local_t2p_l631_a651988f89_181)
                                                                with _roots.heap.statement_context:
                                                                    value_183 = local_t2p_l631_a651988f89_181
                                                                    value_184 = _Cell(value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    value_185 = _Cell("vendor_cordis_src_fiber_ts:4809")
                                                                    _stmt_stack[-1].append(value_185)
                                                                    value_186 = _Cell("runDisposable")
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = _Cell("")
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    def value_191():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_191()
                                                                        return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a), (state, ))
                                                                    value_192 = _roots.keep(value_191())
                                                                    value_193 = _Cell(value_192)
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_185, value_186, value_187, value_188, value_189, value_190, value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = _Cell(value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = _Cell(value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_198 = local_t2p_l625_0c37b66775_114
                                                                            value_199 = _Cell(value_198)
                                                                            value_200 = _Vector([value_199], 1)
                                                                            local_t2p_l632_8be0073996_200 = _roots.bind(_Cell(value_200))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_202 = _roots.keep(local_t2p_l632_8be0073996_200)
                                                                        value_203 = value_202
                                                                    value_204 = _Cell(value_203)
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = _Cell("runDisposable")
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_206)
                                                                    value_207 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_195, value_197, value_204, value_205, value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = _Cell(value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    value_209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_184, value_208)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_210 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell("isObject")
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = _Cell("isObject")
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_211, value_212, value_213)
                                                                            _stmt_stack[-1].append(value_214)
                                                                            value_215 = _Cell(value_214)
                                                                            _stmt_stack[-1].append(value_215)
                                                                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_216)
                                                                            value_217 = _Cell(value_216)
                                                                            _stmt_stack[-1].append(value_217)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_218 = local_t2p_l631_a651988f89_181
                                                                                    value_219 = _Cell(value_218)
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                                                                    _stmt_stack[-1].append(value_220)
                                                                                    value_221 = _Cell(value_220)
                                                                                    _stmt_stack[-1].append(value_221)
                                                                                    value_222 = _roots.keep(_Vector([value_221], 1))
                                                                                    local_t2p_l633_e0a42c7c9f_222 = _roots.bind(_Cell(value_222))
                                                                                value_224 = _roots.keep(local_t2p_l633_e0a42c7c9f_222)
                                                                                value_225 = value_224
                                                                            value_226 = _Cell(value_225)
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = _Cell("isObject")
                                                                            _stmt_stack[-1].append(value_227)
                                                                            value_228 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_215, value_217, value_226, value_227, value_228)
                                                                            _stmt_stack[-1].append(value_229)
                                                                            local_t2p_l634_a026369f9e_229 = value_229
                                                                            _roots.scopes[-1].append(local_t2p_l634_a026369f9e_229)
                                                                        value_231 = local_t2p_l634_a026369f9e_229
                                                                        value_232 = _Cell(value_231)
                                                                        _stmt_stack[-1].append(value_232)
                                                                        value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_232)
                                                                        if value_233:
                                                                            value_235 = local_t2p_l631_a651988f89_181
                                                                            value_236 = _Cell(value_235)
                                                                            _stmt_stack[-1].append(value_236)
                                                                            value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = _Cell(value_237)
                                                                            _stmt_stack[-1].append(value_238)
                                                                            value_239 = "then"
                                                                            value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                                                            _stmt_stack[-1].append(value_240)
                                                                            value_241 = _Cell(value_240)
                                                                            _stmt_stack[-1].append(value_241)
                                                                            value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_238, value_241)
                                                                            value_243 = value_242
                                                                            value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_243,))
                                                                            _stmt_stack[-1].append(value_244)
                                                                            value_234 = value_244
                                                                        else:
                                                                            value_245 = local_t2p_l634_a026369f9e_229
                                                                            value_234 = value_245
                                                                        value_246 = _roots.keep(value_234)
                                                                    value_247 = _Cell(value_246)
                                                                    _stmt_stack[-1].append(value_247)
                                                                    value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_247)
                                                                    if value_248:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_249 = local_t2p_l631_a651988f89_181
                                                                                        value_250 = _Cell(value_249)
                                                                                        _stmt_stack[-1].append(value_250)
                                                                                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                                                        _stmt_stack[-1].append(value_251)
                                                                                        local_t2p_l635_82f0ee5a18_251 = value_251
                                                                                        _roots.scopes[-1].append(local_t2p_l635_82f0ee5a18_251)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_253 = local_t2p_l613_d8b1291d46_10.get()
                                                                                        _stmt_stack[-1].append(value_253)
                                                                                        value_254 = _Cell(value_253)
                                                                                        _stmt_stack[-1].append(value_254)
                                                                                        value_255 = local_t2p_l635_82f0ee5a18_251
                                                                                        value_256 = _Cell(value_255)
                                                                                        _stmt_stack[-1].append(value_256)
                                                                                        value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_254, value_256)
                                                                                    value_258 = local_t2p_l635_82f0ee5a18_251
                                                                                    value_259 = value_258
                                                                                value_260 = _roots.keep(value_259)
                                                                    else:
                                                                        pass
                                            value_109()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_261():
                                                nonlocal local_t2p_l624_a8286437f2_102
                                                _stmt_stack.append([])
                                                try:
                                                    value_262 = local_t2p_l623_9ee99d117b_97.get()
                                                    _stmt_stack[-1].append(value_262)
                                                    value_263 = _Cell(value_262)
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = local_t2p_l624_a8286437f2_102
                                                    value_265 = value_264 + 1.0
                                                    value_266 = _Cell(value_265)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_263, value_266)
                                                    local_t2p_l624_a8286437f2_102 = value_267
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_261()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_105:
                                if value_105.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l636_6650c94c34_267 = _roots.bind(_Cell(value_105.value))
                                        with _roots.heap.statement_context:
                                            value_269 = None
                                            try:
                                                try:
                                                    def value_271():
                                                        nonlocal local_t2p_l624_a8286437f2_102
                                                        with _roots.heap.statement_context:
                                                            value_272 = local_t2p_l623_9ee99d117b_97.get()
                                                            _stmt_stack[-1].append(value_272)
                                                            value_273 = _Cell(value_272)
                                                            _stmt_stack[-1].append(value_273)
                                                            value_274 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_273)
                                                    value_271()
                                                except _Thrown as value_270:
                                                    if value_270.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l637_47b830c661_274 = _roots.bind(_Cell(value_270.value))
                                                    else:
                                                        raise
                                            except BaseException as value_270:
                                                value_269 = value_270
                                            if not isinstance(value_269, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_269):
                                                        pass
                                                except BaseException as value_270:
                                                    value_269 = value_270
                                            if value_269 is not None:
                                                raise value_269
                                        _stmt_stack.append([])
                                        try:
                                            value_276 = local_t2p_l636_6650c94c34_267.get()
                                            _stmt_stack[-1].append(value_276)
                                            raise _Thrown("_exception_e18b50ad06c684", value_276, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_105:
                            value_104 = value_105
                        if not isinstance(value_104, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_104):
                                    _stmt_stack.append([])
                                    try:
                                        value_277 = local_t2p_l623_9ee99d117b_97.get()
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell(value_277)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_278)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_105:
                                value_104 = value_105
                        if value_104 is not None:
                            raise value_104
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_280 = local_t2p_l613_d8b1291d46_10.get()
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281)
                            _stmt_stack[-1].append(value_282)
                            local_t2p_l638_6444e06f1d_282 = value_282
                            _roots.scopes[-1].append(local_t2p_l638_6444e06f1d_282)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_284 = local_t2p_l609_8eb6f84026_3.get()
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l638_6444e06f1d_282
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_285, value_287)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_289 = local_t2p_l638_6444e06f1d_282
                        value_290 = value_289
                    value_291 = _roots.keep(value_290)
                raise _Return(value_291)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_292)
                raise _Return(value_292)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2(state, local_t2p_l679_59386d15de_0, local_t2p_l680_60d4bff0cf_1, local_t2p_l681_68a5fc9c41_2, local_t2p_l682_ba80ab6d2f_3, local_t2p_l683_80b808841d_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2 = True
    with state._heap.frame(state, (local_t2p_l679_59386d15de_0, local_t2p_l680_60d4bff0cf_1, local_t2p_l681_68a5fc9c41_2, local_t2p_l682_ba80ab6d2f_3, local_t2p_l683_80b808841d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l679_59386d15de_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l683_80b808841d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l680_60d4bff0cf_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l681_68a5fc9c41_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d(state, local_t2p_l731_e461b371ea_0, local_t2p_l732_e28acc78b3_1, local_t2p_l733_6213e045f8_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d = True
    with state._heap.frame(state, (local_t2p_l731_e461b371ea_0, local_t2p_l732_e28acc78b3_1, local_t2p_l733_6213e045f8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l733_6213e045f8_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4(state, local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, local_t2p_l764_cc48d4c60a_2, local_t2p_l765_375e29e749_3, local_t2p_l766_b9767ceb6a_4, local_t2p_l767_4e0b331f2b_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4, unit_46d50e75275d, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4 = True
    with state._heap.frame(state, (local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, local_t2p_l764_cc48d4c60a_2, local_t2p_l765_375e29e749_3, local_t2p_l766_b9767ceb6a_4, local_t2p_l767_4e0b331f2b_5,)) as _roots:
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
                                value_7 = _Cell("Promise")
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(True)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l768_78a200b398_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l768_78a200b398_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l768_78a200b398_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "resolve"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l769_9461ad846f_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l769_9461ad846f_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l768_78a200b398_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l769_9461ad846f_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l770_844ab64cac_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l770_844ab64cac_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l770_844ab64cac_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l768_78a200b398_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l769_9461ad846f_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l767_4e0b331f2b_5.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l771_ef86241590_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l771_ef86241590_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l772_01e028b4d2_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l772_01e028b4d2_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l772_01e028b4d2_38
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = "then"
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l773_25a2d54c13_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l773_25a2d54c13_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l772_01e028b4d2_38
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l773_25a2d54c13_45
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l774_f1bfee5ad1_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l774_f1bfee5ad1_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l772_01e028b4d2_38
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l773_25a2d54c13_45
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_59 = _Cell("")
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(0.0)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("")
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l762_958dc011ef_0.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l763_8a8c0ae1d2_1.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            def value_68(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_69 = capture0.get()
                                    value_70 = _Cell(value_69)
                                    value_71 = capture1.get()
                                    value_72 = _Cell(value_71)
                                    return value_68(value_70, value_72)
                                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c), (state, capture0, capture1,))
                            value_73 = _roots.keep(value_68(value_65, value_67))
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_59, value_60, value_61, value_62, value_63, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(1.0)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l763_8a8c0ae1d2_1.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l762_958dc011ef_0.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            def value_83(capture0, capture1):
                                def invoke(argument2, argument3):
                                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_84 = capture0.get()
                                    value_85 = _Cell(value_84)
                                    value_86 = capture1.get()
                                    value_87 = _Cell(value_86)
                                    return value_83(value_85, value_87)
                                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb), (state, capture0, capture1,))
                            value_88 = _roots.keep(value_83(value_80, value_82))
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_77, value_78, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _roots.keep(_Vector([value_76, value_91], 2))
                            local_t2p_l775_706758f197_92 = _roots.bind(_Cell(value_92))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l775_706758f197_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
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
            try:
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_99)
                return value_99
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029(state, local_t2p_l776_8a3d472d54_0, local_t2p_l777_73013fae5a_1, local_t2p_l778_53aa33fb10_2, local_t2p_l779_c8c1da2317_3, local_t2p_l780_fbfd6948bc_4, local_t2p_l781_c47e86511d_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029 = True
    with state._heap.frame(state, (local_t2p_l776_8a3d472d54_0, local_t2p_l777_73013fae5a_1, local_t2p_l778_53aa33fb10_2, local_t2p_l779_c8c1da2317_3, local_t2p_l780_fbfd6948bc_4, local_t2p_l781_c47e86511d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l776_8a3d472d54_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l777_73013fae5a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l781_c47e86511d_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l778_53aa33fb10_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l779_c8c1da2317_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l781_c47e86511d_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb(state, local_t2p_l929_04d031ed53_0, local_t2p_l930_8fc8a77fd2_1, local_t2p_l931_ee078de018_2, local_t2p_l932_91bedf4b7a_3, local_t2p_l933_33669da8e1_4, local_t2p_l934_aad8be63d6_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb = True
    with state._heap.frame(state, (local_t2p_l929_04d031ed53_0, local_t2p_l930_8fc8a77fd2_1, local_t2p_l931_ee078de018_2, local_t2p_l932_91bedf4b7a_3, local_t2p_l933_33669da8e1_4, local_t2p_l934_aad8be63d6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l930_8fc8a77fd2_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("ctx")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("logger")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l935_a115a2bb49_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l935_a115a2bb49_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l935_a115a2bb49_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "error"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l936_06c9f58fca_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l936_06c9f58fca_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l935_a115a2bb49_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l936_06c9f58fca_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l937_05a72c8605_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l937_05a72c8605_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l937_05a72c8605_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l935_a115a2bb49_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l936_06c9f58fca_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l934_aad8be63d6_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l938_4acf75f896_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l938_4acf75f896_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece(state, local_t2p_l1137_12b0df9f81_0, local_t2p_l1138_803c20f5a9_1, local_t2p_l1139_adc0719576_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece, unit_065c0f55de4e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece = True
    with state._heap.frame(state, (local_t2p_l1137_12b0df9f81_0, local_t2p_l1138_803c20f5a9_1, local_t2p_l1139_adc0719576_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1137_12b0df9f81_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1138_803c20f5a9_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171(state, local_t2p_l1375_ec670c2adc_0, local_t2p_l1376_1843ceeb01_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171, unit_232313f05355, unit_60fbd6d9aa40, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171 = True
    with state._heap.frame(state, (local_t2p_l1375_ec670c2adc_0, local_t2p_l1376_1843ceeb01_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1376_1843ceeb01_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1376_1843ceeb01_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_runner")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1376_1843ceeb01_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("oldEpoch_25798")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_14, value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1376_1843ceeb01_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1375_ec670c2adc_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd(state, local_t2p_l1383_af411e62a2_0, local_t2p_l1384_fdd4fd397e_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd = True
    with state._heap.frame(state, (local_t2p_l1383_af411e62a2_0, local_t2p_l1384_fdd4fd397e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1384_fdd4fd397e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1383_af411e62a2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1(state, local_t2p_l1389_9c7da1fcaa_0, local_t2p_l1390_68d6b882e2_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1 = True
    with state._heap.frame(state, (local_t2p_l1389_9c7da1fcaa_0, local_t2p_l1390_68d6b882e2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1390_68d6b882e2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1390_68d6b882e2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1389_9c7da1fcaa_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97(state, local_t2p_l1485_573a8904c7_0, local_t2p_l1486_be99b795f5_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97, unit_4d89f1d7a209, unit_5bbac5f8a3a6, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f12dc68dab1e, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97 = True
    with state._heap.frame(state, (local_t2p_l1485_573a8904c7_0, local_t2p_l1486_be99b795f5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1486_be99b795f5_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1487_b1015d86fd_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1487_b1015d86fd_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1487_b1015d86fd_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "_updateState"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1488_22110936e9_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1488_22110936e9_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1487_b1015d86fd_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1488_22110936e9_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1489_0387b22330_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1489_0387b22330_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l1489_0387b22330_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l1487_b1015d86fd_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1488_22110936e9_12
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
                            value_31 = local_t2p_l1485_573a8904c7_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1486_be99b795f5_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _Cell(value_38)
                                    value_40 = capture1.get()
                                    value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                                    value_42 = _Cell(value_41)
                                    return value_37(value_39, value_42)
                                return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826), (state, capture0, capture1,))
                            value_43 = _roots.keep(value_37(value_32, value_36))
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_26, value_27, value_28, value_29, value_30, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_46], 1))
                            local_t2p_l1490_39ba8a5477_47 = _roots.bind(_Cell(value_47))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l1490_39ba8a5477_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l1486_be99b795f5_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1485_573a8904c7_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                def value_58(capture0):
                    def invoke(argument1):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682(state, capture0, _Cell(argument1))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _Cell(value_59)
                        return value_58(value_60)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682), (state, capture0,))
                value_61 = _roots.keep(value_58(value_57))
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_55, value_62)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701(state, local_t2p_l1508_b6b480bde9_0, local_t2p_l1509_b53483743d_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701 = True
    with state._heap.frame(state, (local_t2p_l1508_b6b480bde9_0, local_t2p_l1509_b53483743d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1509_b53483743d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1508_b6b480bde9_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_4, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6(state, local_t2p_l1602_96c3d7e989_0, local_t2p_l1603_f1dcd035a8_1, local_t2p_l1604_f70011fe1b_2, local_t2p_l1605_60750d9a57_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6, unit_a28d0c353178, unit_c5fed1039dd5, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6 = True
    with state._heap.frame(state, (local_t2p_l1602_96c3d7e989_0, local_t2p_l1603_f1dcd035a8_1, local_t2p_l1604_f70011fe1b_2, local_t2p_l1605_60750d9a57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1604_f70011fe1b_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1605_60750d9a57_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1606_9baef8b129_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1606_9baef8b129_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1606_9baef8b129_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("@t2:async:27540:27544:parameterInput")
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1605_60750d9a57_3.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, value_15, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l1606_9baef8b129_9
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("info_27540")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("info")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_23, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l1606_9baef8b129_9
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1602_96c3d7e989_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l1603_f1dcd035a8_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            def value_34(capture0, capture1):
                                def invoke(argument2):
                                    return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_35 = capture0.get()
                                    value_36 = _Cell(value_35)
                                    value_37 = capture1.get()
                                    value_38 = _Cell(value_37)
                                    return value_34(value_36, value_38)
                                return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc), (state, capture0, capture1,))
                            value_39 = _roots.keep(value_34(value_31, value_33))
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_29, value_40)
                            _stmt_stack[-1].append(value_41)
                            raise _Return(value_41)
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l1607_c66fa577de_41 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l1606_9baef8b129_9
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1607_c66fa577de_41.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_44, value_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1606_9baef8b129_9
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    raise _Return(value_50)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48(state, local_t2p_l1710_9db5d9f9de_0, local_t2p_l1711_eff5b67206_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48 = True
    with state._heap.frame(state, (local_t2p_l1710_9db5d9f9de_0, local_t2p_l1711_eff5b67206_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1711_eff5b67206_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("execution_26746")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1711_eff5b67206_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1711_eff5b67206_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1710_9db5d9f9de_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd(state, local_t2p_l1716_01c8f5e0f8_0, local_t2p_l1717_aa343da678_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd = True
    with state._heap.frame(state, (local_t2p_l1716_01c8f5e0f8_0, local_t2p_l1717_aa343da678_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1717_aa343da678_1.get()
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
                        local_t2p_l1718_b778939fb9_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1718_b778939fb9_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1718_b778939fb9_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "resolve"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1719_f3dbdfe22f_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1719_f3dbdfe22f_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1718_b778939fb9_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1719_f3dbdfe22f_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1720_a205effc23_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1720_a205effc23_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1720_a205effc23_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1718_b778939fb9_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1719_f3dbdfe22f_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l1721_2091e83c55_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l1721_2091e83c55_28)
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
                value_37 = local_t2p_l1717_aa343da678_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1716_01c8f5e0f8_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0):
                    def invoke(argument1):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9(state, capture0, _Cell(argument1))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        return value_41(value_43)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2(state, local_t2p_l1764_761977bbe0_0, local_t2p_l1765_66a86edfd2_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2 = True
    with state._heap.frame(state, (local_t2p_l1764_761977bbe0_0, local_t2p_l1765_66a86edfd2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1765_66a86edfd2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7(state, local_t2p_l1766_b803a03842_0, local_t2p_l1767_da81caf929_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7 = True
    with state._heap.frame(state, (local_t2p_l1766_b803a03842_0, local_t2p_l1767_da81caf929_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1767_da81caf929_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1767_da81caf929_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1766_b803a03842_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54(state, local_t2p_l2074_aa09c032c7_0, local_t2p_l2075_a1551d4a7a_1, local_t2p_l2076_9111a9729a_2, local_t2p_l2077_098d73c45b_3, local_t2p_l2078_8b5896a18e_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54 = True
    with state._heap.frame(state, (local_t2p_l2074_aa09c032c7_0, local_t2p_l2075_a1551d4a7a_1, local_t2p_l2076_9111a9729a_2, local_t2p_l2077_098d73c45b_3, local_t2p_l2078_8b5896a18e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2074_aa09c032c7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2078_8b5896a18e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2079_8512047026_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2079_8512047026_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l2079_8512047026_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l2074_aa09c032c7_0.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l2075_a1551d4a7a_1.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l2076_9111a9729a_2.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            def value_22(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_23 = capture0.get()
                                    value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                                    value_25 = _Cell(value_24)
                                    value_26 = capture1.get()
                                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                                    value_28 = _Cell(value_27)
                                    value_29 = capture2.get()
                                    value_30 = _Cell(value_29)
                                    return value_22(value_25, value_28, value_30)
                                return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961), (state, capture0, capture1, capture2,))
                            value_31 = _roots.keep(value_22(value_17, value_19, value_21))
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_15, value_32)
                            _stmt_stack[-1].append(value_33)
                            raise _Return(value_33)
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_13.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l2080_34b6c3a29c_33 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l2079_8512047026_10
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l2080_34b6c3a29c_33.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_36, value_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l2079_8512047026_10
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    raise _Return(value_42)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3 = False
def fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3"
    global _linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("kValidationError")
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

_linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe = False
def fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe"
    global _linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Fiber")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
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
