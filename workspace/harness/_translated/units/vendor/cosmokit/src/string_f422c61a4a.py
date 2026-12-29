# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6 = False
def fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6"
    global _linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_5 = local_t2p_l4_683efe3e44_3.get()
                                local_t2p_l5_b0cb50bf84_5 = value_5
                                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_5)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l5_b0cb50bf84_5
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = "charAt"
                                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l6_67104717c4_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l6_67104717c4_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l5_b0cb50bf84_5
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l6_67104717c4_12
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l7_cf2c831fd4_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = local_t2p_l7_cf2c831fd4_18
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l5_b0cb50bf84_5
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l6_67104717c4_12
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            with _roots.heap.scope_context:
                                try:
                                    value_26 = 0.0
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                                    value_28 = _Cell(value_27)
                                    value_29 = _Vector([value_28], 1)
                                    local_t2p_l8_73d7c64049_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l8_73d7c64049_29)
                                value_32 = value_31
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = value_34
                        local_t2p_l9_48b1474cb7_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l9_48b1474cb7_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = "toUpperCase"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l10_bfb1783f2d_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l9_48b1474cb7_35
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l10_bfb1783f2d_42
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l11_3de17e38ad_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l11_3de17e38ad_48
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l9_48b1474cb7_35
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l10_bfb1783f2d_42
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l12_ce5cecb714_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l12_ce5cecb714_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    try:
                        value_64 = local_t2p_l4_683efe3e44_3.get()
                        local_t2p_l13_7c5e0b83ce_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_64)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l13_7c5e0b83ce_64
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = "slice"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l14_1e0578a88a_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l13_7c5e0b83ce_64
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l14_1e0578a88a_71
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l15_c11a0aeb31_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = local_t2p_l15_c11a0aeb31_77
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l13_7c5e0b83ce_64
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = local_t2p_l14_1e0578a88a_71
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    with _roots.heap.scope_context:
                        try:
                            value_85 = 1.0
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
                            value_87 = _Cell(value_86)
                            value_88 = _Vector([value_87], 1)
                            local_t2p_l16_0ee134e0ea_88 = _roots.bind(_Cell(value_88))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_90 = _roots.keep(local_t2p_l16_0ee134e0ea_88)
                        value_91 = value_90
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_63, value_95)
                _stmt_stack[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1 = False
def fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1"
    global _linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1 = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_5 = local_t2p_l20_414de710bd_3.get()
                                local_t2p_l21_5df930dc86_5 = value_5
                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_5)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l21_5df930dc86_5
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = "charAt"
                                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l22_ac72df1520_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l21_5df930dc86_5
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l22_ac72df1520_12
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l23_70c7383ef8_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = local_t2p_l23_70c7383ef8_18
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l21_5df930dc86_5
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l22_ac72df1520_12
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            with _roots.heap.scope_context:
                                try:
                                    value_26 = 0.0
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                                    value_28 = _Cell(value_27)
                                    value_29 = _Vector([value_28], 1)
                                    local_t2p_l24_80c640f929_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l24_80c640f929_29)
                                value_32 = value_31
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = value_34
                        local_t2p_l25_e68f9c066f_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l25_e68f9c066f_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = "toLowerCase"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l26_3953cfda15_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l25_e68f9c066f_35
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l26_3953cfda15_42
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l27_bbe1d21ecf_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l27_bbe1d21ecf_48
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l25_e68f9c066f_35
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l26_3953cfda15_42
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l28_fa5f01525c_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l28_fa5f01525c_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    try:
                        value_64 = local_t2p_l20_414de710bd_3.get()
                        local_t2p_l29_4c5d1997b2_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_64)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l29_4c5d1997b2_64
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = "slice"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l30_f4b3324412_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l29_4c5d1997b2_64
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l30_f4b3324412_71
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l31_c45a39a612_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = local_t2p_l31_c45a39a612_77
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l29_4c5d1997b2_64
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = local_t2p_l30_f4b3324412_71
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    with _roots.heap.scope_context:
                        try:
                            value_85 = 1.0
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
                            value_87 = _Cell(value_86)
                            value_88 = _Vector([value_87], 1)
                            local_t2p_l32_adacdc6612_88 = _roots.bind(_Cell(value_88))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_90 = _roots.keep(local_t2p_l32_adacdc6612_88)
                        value_91 = value_90
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_63, value_95)
                _stmt_stack[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7 = False
def fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7"
    global _linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6d08b650da
    if not _linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l36_817f2a98e4_3.get()
                        local_t2p_l37_91a9f6584d_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l37_91a9f6584d_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "replace"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l38_1ba6fabe56_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l37_91a9f6584d_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l38_1ba6fabe56_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l39_f5e4bdac94_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l39_f5e4bdac94_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l37_91a9f6584d_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l38_1ba6fabe56_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = _Cell("/[_-][a-z]/g")
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(1.0)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            def value_34():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_34()
                                return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50), (state, ))
                            value_35 = _roots.keep(value_34())
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_29, value_30, value_31, value_32, value_33, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_28, value_38], 2))
                            local_t2p_l40_8779ef86a9_39 = _roots.bind(_Cell(value_39))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l40_8779ef86a9_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_46)
                return value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39 = False
def fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5):
    "Generated function: fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39"
    global _linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("output")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l47_e24738c294_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("state")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l48_6e13c3f6c3_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l47_e24738c294_9.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    try:
                        value_17 = _Vector([], 0)
                        local_t2p_l49_dfa465f779_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l49_dfa465f779_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l48_6e13c3f6c3_13.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = 0.0
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = _Cell("i")
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l50_a93244f920_33 = _roots.bind(_Cell(value_33))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l50_a93244f920_33.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = 0.0
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l50_a93244f920_33.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l50_a93244f920_33.value = value_43
                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l50_a93244f920_33.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l44_98e87f3811_3.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell("length")
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("Lt")
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_47, value_52, value_53)
                                value_55 = value_54
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                                value_59 = value_58
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_59:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_60 = _Cell("code")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(False)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_60, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        local_t2p_l51_495981ac44_62 = _roots.bind(_Cell(value_62))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_64 = local_t2p_l51_495981ac44_62.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        def value_66():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_67 = local_t2p_l44_98e87f3811_3.get()
                                                    local_t2p_l52_4223434bf1_67 = value_67
                                                    _roots.scopes[-1].append(local_t2p_l52_4223434bf1_67)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_69 = local_t2p_l52_4223434bf1_67
                                                    value_70 = _Cell(value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = "charCodeAt"
                                                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    local_t2p_l53_5fc9cb59f5_74 = value_74
                                                    _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_74)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_76 = local_t2p_l52_4223434bf1_67
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = local_t2p_l53_5fc9cb59f5_74
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    local_t2p_l54_0591951947_80 = value_80
                                                    _roots.scopes[-1].append(local_t2p_l54_0591951947_80)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_82 = local_t2p_l54_0591951947_80
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = local_t2p_l52_4223434bf1_67
                                                value_85 = _Cell(value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = local_t2p_l53_5fc9cb59f5_74
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_88 = local_t2p_l50_a93244f920_33.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = _Cell(value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _roots.keep(_Vector([value_91], 1))
                                                        local_t2p_l55_88de113ff7_92 = _roots.bind(_Cell(value_92))
                                                    value_94 = _roots.keep(local_t2p_l55_88de113ff7_92)
                                                    value_95 = value_94
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = value_97
                                            return value_98
                                        value_99 = _roots.keep(value_66())
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_100)
                                    with _roots.heap.statement_context:
                                        def value_102():
                                            try:
                                                local_t2p_l56_3eec12e389_102 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_104 = local_t2p_l56_3eec12e389_102
                                                if value_104:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_105 = local_t2p_l51_495981ac44_62.get()
                                                                _stmt_stack[-1].append(value_105)
                                                                value_106 = _Cell(value_105)
                                                                _stmt_stack[-1].append(value_106)
                                                                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                                                _stmt_stack[-1].append(value_107)
                                                                value_108 = _Cell(value_107)
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = 65.0
                                                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_109,))
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = _Cell(value_110)
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = _Cell("Ge")
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_108, value_111, value_112)
                                                                value_114 = value_113
                                                                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                                                                _stmt_stack[-1].append(value_115)
                                                                local_t2p_l57_b6d032597d_115 = value_115
                                                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_115)
                                                            value_117 = local_t2p_l57_b6d032597d_115
                                                            value_118 = _Cell(value_117)
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                                                            if value_119:
                                                                value_121 = local_t2p_l51_495981ac44_62.get()
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = _Cell(value_121)
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = 90.0
                                                                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_125,))
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = _Cell(value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = _Cell("Le")
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_124, value_127, value_128)
                                                                value_130 = value_129
                                                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                                                                _stmt_stack[-1].append(value_131)
                                                                value_120 = value_131
                                                            else:
                                                                value_132 = local_t2p_l57_b6d032597d_115
                                                                value_120 = value_132
                                                            value_133 = _roots.keep(value_120)
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                                                        if value_135:
                                                            try:
                                                                local_t2p_l56_3eec12e389_102 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_136 = local_t2p_l48_6e13c3f6c3_13.get()
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell(value_136)
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = _Cell(value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = 1.0
                                                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_140,))
                                                                _stmt_stack[-1].append(value_141)
                                                                value_142 = _Cell(value_141)
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_139, value_142)
                                                                value_144 = value_143
                                                                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                                                if value_147:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_148 = _Cell("next")
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_148, value_149)
                                                                            _stmt_stack[-1].append(value_150)
                                                                            local_t2p_l58_6c79e4146d_150 = value_150
                                                                            _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_150)
                                                                        with _roots.heap.statement_context:
                                                                            value_152 = local_t2p_l58_6c79e4146d_150
                                                                            value_153 = _Cell(value_152)
                                                                            _stmt_stack[-1].append(value_153)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_154 = local_t2p_l44_98e87f3811_3.get()
                                                                                    local_t2p_l59_1390630493_154 = value_154
                                                                                    _roots.scopes[-1].append(local_t2p_l59_1390630493_154)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_156 = local_t2p_l59_1390630493_154
                                                                                    value_157 = _Cell(value_156)
                                                                                    _stmt_stack[-1].append(value_157)
                                                                                    value_158 = "charCodeAt"
                                                                                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                                                                    _stmt_stack[-1].append(value_159)
                                                                                    value_160 = _Cell(value_159)
                                                                                    _stmt_stack[-1].append(value_160)
                                                                                    value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                                                                                    _stmt_stack[-1].append(value_161)
                                                                                    local_t2p_l60_9f8a8b22eb_161 = value_161
                                                                                    _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_161)
                                                                                with _roots.heap.statement_context:
                                                                                    value_163 = local_t2p_l59_1390630493_154
                                                                                    value_164 = _Cell(value_163)
                                                                                    _stmt_stack[-1].append(value_164)
                                                                                    value_165 = local_t2p_l60_9f8a8b22eb_161
                                                                                    value_166 = _Cell(value_165)
                                                                                    _stmt_stack[-1].append(value_166)
                                                                                    value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                                                                                    _stmt_stack[-1].append(value_167)
                                                                                    local_t2p_l61_2f58a2b6a6_167 = value_167
                                                                                    _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_167)
                                                                                value_169 = local_t2p_l61_2f58a2b6a6_167
                                                                                value_170 = _Cell(value_169)
                                                                                _stmt_stack[-1].append(value_170)
                                                                                value_171 = local_t2p_l59_1390630493_154
                                                                                value_172 = _Cell(value_171)
                                                                                _stmt_stack[-1].append(value_172)
                                                                                value_173 = local_t2p_l60_9f8a8b22eb_161
                                                                                value_174 = _Cell(value_173)
                                                                                _stmt_stack[-1].append(value_174)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_175 = local_t2p_l50_a93244f920_33.get()
                                                                                        _stmt_stack[-1].append(value_175)
                                                                                        value_176 = _Cell(value_175)
                                                                                        _stmt_stack[-1].append(value_176)
                                                                                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                                                                                        _stmt_stack[-1].append(value_177)
                                                                                        value_178 = _Cell(value_177)
                                                                                        _stmt_stack[-1].append(value_178)
                                                                                        value_179 = 1.0
                                                                                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
                                                                                        _stmt_stack[-1].append(value_180)
                                                                                        value_181 = _Cell(value_180)
                                                                                        _stmt_stack[-1].append(value_181)
                                                                                        value_182 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_178, value_181)
                                                                                        _stmt_stack[-1].append(value_182)
                                                                                        value_183 = _Cell(value_182)
                                                                                        _stmt_stack[-1].append(value_183)
                                                                                        value_184 = _roots.keep(_Vector([value_183], 1))
                                                                                        local_t2p_l62_b3013a9588_184 = _roots.bind(_Cell(value_184))
                                                                                    value_186 = _roots.keep(local_t2p_l62_b3013a9588_184)
                                                                                    value_187 = value_186
                                                                                value_188 = _Cell(value_187)
                                                                                _stmt_stack[-1].append(value_188)
                                                                                value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_188)
                                                                                _stmt_stack[-1].append(value_189)
                                                                                value_190 = value_189
                                                                            value_191 = _Cell(value_190)
                                                                            _stmt_stack[-1].append(value_191)
                                                                            value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_191)
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_193 = local_t2p_l58_6c79e4146d_150
                                                                                    value_194 = _Cell(value_193)
                                                                                    _stmt_stack[-1].append(value_194)
                                                                                    value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                                                                                    _stmt_stack[-1].append(value_195)
                                                                                    value_196 = _Cell(value_195)
                                                                                    _stmt_stack[-1].append(value_196)
                                                                                    value_197 = 97.0
                                                                                    value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_197,))
                                                                                    _stmt_stack[-1].append(value_198)
                                                                                    value_199 = _Cell(value_198)
                                                                                    _stmt_stack[-1].append(value_199)
                                                                                    value_200 = _Cell("Ge")
                                                                                    _stmt_stack[-1].append(value_200)
                                                                                    value_201 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_196, value_199, value_200)
                                                                                    value_202 = value_201
                                                                                    value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_202,))
                                                                                    _stmt_stack[-1].append(value_203)
                                                                                    local_t2p_l63_db453540ac_203 = value_203
                                                                                    _roots.scopes[-1].append(local_t2p_l63_db453540ac_203)
                                                                                value_205 = local_t2p_l63_db453540ac_203
                                                                                value_206 = _Cell(value_205)
                                                                                _stmt_stack[-1].append(value_206)
                                                                                value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_206)
                                                                                if value_207:
                                                                                    value_209 = local_t2p_l58_6c79e4146d_150
                                                                                    value_210 = _Cell(value_209)
                                                                                    _stmt_stack[-1].append(value_210)
                                                                                    value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                                                                                    _stmt_stack[-1].append(value_211)
                                                                                    value_212 = _Cell(value_211)
                                                                                    _stmt_stack[-1].append(value_212)
                                                                                    value_213 = 122.0
                                                                                    value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_213,))
                                                                                    _stmt_stack[-1].append(value_214)
                                                                                    value_215 = _Cell(value_214)
                                                                                    _stmt_stack[-1].append(value_215)
                                                                                    value_216 = _Cell("Le")
                                                                                    _stmt_stack[-1].append(value_216)
                                                                                    value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_212, value_215, value_216)
                                                                                    value_218 = value_217
                                                                                    value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_218,))
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    value_208 = value_219
                                                                                else:
                                                                                    value_220 = local_t2p_l63_db453540ac_203
                                                                                    value_208 = value_220
                                                                                value_221 = _roots.keep(value_208)
                                                                            value_222 = _Cell(value_221)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_222)
                                                                            if value_223:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_224():
                                                                                        nonlocal local_t2p_l56_3eec12e389_102
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_225 = local_t2p_l47_e24738c294_9.get()
                                                                                                _stmt_stack[-1].append(value_225)
                                                                                                value_226 = _Cell(value_225)
                                                                                                _stmt_stack[-1].append(value_226)
                                                                                                value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                                                                                                _stmt_stack[-1].append(value_227)
                                                                                                local_t2p_l64_adcd6ff785_227 = value_227
                                                                                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_227)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_229 = local_t2p_l64_adcd6ff785_227
                                                                                                value_230 = _Cell(value_229)
                                                                                                _stmt_stack[-1].append(value_230)
                                                                                                value_231 = "push"
                                                                                                value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                                                                                                _stmt_stack[-1].append(value_232)
                                                                                                value_233 = _Cell(value_232)
                                                                                                _stmt_stack[-1].append(value_233)
                                                                                                value_234 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_230, value_233)
                                                                                                _stmt_stack[-1].append(value_234)
                                                                                                local_t2p_l65_f9c133897b_234 = value_234
                                                                                                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_234)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_236 = local_t2p_l64_adcd6ff785_227
                                                                                                value_237 = _Cell(value_236)
                                                                                                _stmt_stack[-1].append(value_237)
                                                                                                value_238 = local_t2p_l65_f9c133897b_234
                                                                                                value_239 = _Cell(value_238)
                                                                                                _stmt_stack[-1].append(value_239)
                                                                                                value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_237, value_239)
                                                                                                _stmt_stack[-1].append(value_240)
                                                                                                local_t2p_l66_5e235f308e_240 = value_240
                                                                                                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_240)
                                                                                            value_242 = local_t2p_l66_5e235f308e_240
                                                                                            value_243 = _Cell(value_242)
                                                                                            _stmt_stack[-1].append(value_243)
                                                                                            value_244 = local_t2p_l64_adcd6ff785_227
                                                                                            value_245 = _Cell(value_244)
                                                                                            _stmt_stack[-1].append(value_245)
                                                                                            value_246 = local_t2p_l65_f9c133897b_234
                                                                                            value_247 = _Cell(value_246)
                                                                                            _stmt_stack[-1].append(value_247)
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_248 = local_t2p_l46_1d7e83e9bb_5.get()
                                                                                                    value_249 = _Cell(value_248)
                                                                                                    value_250 = _Vector([value_249], 1)
                                                                                                    local_t2p_l67_c324e1f797_250 = _roots.bind(_Cell(value_250))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_252 = _roots.keep(local_t2p_l67_c324e1f797_250)
                                                                                                value_253 = value_252
                                                                                            value_254 = _Cell(value_253)
                                                                                            _stmt_stack[-1].append(value_254)
                                                                                            value_255 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_243, value_245, value_247, value_254)
                                                                                            _stmt_stack[-1].append(value_255)
                                                                                            value_256 = value_255
                                                                                        return value_256
                                                                                    value_257 = _roots.keep(value_224())
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_258 = local_t2p_l47_e24738c294_9.get()
                                                                                    _stmt_stack[-1].append(value_258)
                                                                                    value_259 = _Cell(value_258)
                                                                                    _stmt_stack[-1].append(value_259)
                                                                                    value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                                                                                    _stmt_stack[-1].append(value_260)
                                                                                    local_t2p_l68_7c1e8a52bd_260 = value_260
                                                                                    _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_260)
                                                                                with _roots.heap.statement_context:
                                                                                    value_262 = local_t2p_l68_7c1e8a52bd_260
                                                                                    value_263 = _Cell(value_262)
                                                                                    _stmt_stack[-1].append(value_263)
                                                                                    value_264 = "push"
                                                                                    value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                                                                    _stmt_stack[-1].append(value_265)
                                                                                    value_266 = _Cell(value_265)
                                                                                    _stmt_stack[-1].append(value_266)
                                                                                    value_267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_263, value_266)
                                                                                    _stmt_stack[-1].append(value_267)
                                                                                    local_t2p_l69_b7c6e616fa_267 = value_267
                                                                                    _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_267)
                                                                                with _roots.heap.statement_context:
                                                                                    value_269 = local_t2p_l68_7c1e8a52bd_260
                                                                                    value_270 = _Cell(value_269)
                                                                                    _stmt_stack[-1].append(value_270)
                                                                                    value_271 = local_t2p_l69_b7c6e616fa_267
                                                                                    value_272 = _Cell(value_271)
                                                                                    _stmt_stack[-1].append(value_272)
                                                                                    value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_270, value_272)
                                                                                    _stmt_stack[-1].append(value_273)
                                                                                    local_t2p_l70_df915044d4_273 = value_273
                                                                                    _roots.scopes[-1].append(local_t2p_l70_df915044d4_273)
                                                                                value_275 = local_t2p_l70_df915044d4_273
                                                                                value_276 = _Cell(value_275)
                                                                                _stmt_stack[-1].append(value_276)
                                                                                value_277 = local_t2p_l68_7c1e8a52bd_260
                                                                                value_278 = _Cell(value_277)
                                                                                _stmt_stack[-1].append(value_278)
                                                                                value_279 = local_t2p_l69_b7c6e616fa_267
                                                                                value_280 = _Cell(value_279)
                                                                                _stmt_stack[-1].append(value_280)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_281 = local_t2p_l51_495981ac44_62.get()
                                                                                        _stmt_stack[-1].append(value_281)
                                                                                        value_282 = _Cell(value_281)
                                                                                        _stmt_stack[-1].append(value_282)
                                                                                        value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                                                                        _stmt_stack[-1].append(value_283)
                                                                                        value_284 = _Cell(value_283)
                                                                                        _stmt_stack[-1].append(value_284)
                                                                                        value_285 = 32.0
                                                                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_285,))
                                                                                        _stmt_stack[-1].append(value_286)
                                                                                        value_287 = _Cell(value_286)
                                                                                        _stmt_stack[-1].append(value_287)
                                                                                        value_288 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_284, value_287)
                                                                                        _stmt_stack[-1].append(value_288)
                                                                                        value_289 = _Cell(value_288)
                                                                                        _stmt_stack[-1].append(value_289)
                                                                                        value_290 = _roots.keep(_Vector([value_289], 1))
                                                                                        local_t2p_l71_410ee583b3_290 = _roots.bind(_Cell(value_290))
                                                                                    value_292 = _roots.keep(local_t2p_l71_410ee583b3_290)
                                                                                    value_293 = value_292
                                                                                value_294 = _Cell(value_293)
                                                                                _stmt_stack[-1].append(value_294)
                                                                                value_295 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_276, value_278, value_280, value_294)
                                                                                _stmt_stack[-1].append(value_295)
                                                                                value_296 = value_295
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_297 = local_t2p_l48_6e13c3f6c3_13.get()
                                                                        _stmt_stack[-1].append(value_297)
                                                                        value_298 = _Cell(value_297)
                                                                        _stmt_stack[-1].append(value_298)
                                                                        value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                                                                        _stmt_stack[-1].append(value_299)
                                                                        value_300 = _Cell(value_299)
                                                                        _stmt_stack[-1].append(value_300)
                                                                        value_301 = 0.0
                                                                        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_301,))
                                                                        _stmt_stack[-1].append(value_302)
                                                                        value_303 = _Cell(value_302)
                                                                        _stmt_stack[-1].append(value_303)
                                                                        value_304 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_300, value_303)
                                                                        value_305 = not (value_304)
                                                                        value_306 = value_305
                                                                        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_306,))
                                                                        _stmt_stack[-1].append(value_307)
                                                                        value_308 = _Cell(value_307)
                                                                        _stmt_stack[-1].append(value_308)
                                                                        value_309 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_308)
                                                                        if value_309:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_310 = local_t2p_l47_e24738c294_9.get()
                                                                                        _stmt_stack[-1].append(value_310)
                                                                                        value_311 = _Cell(value_310)
                                                                                        _stmt_stack[-1].append(value_311)
                                                                                        value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311)
                                                                                        _stmt_stack[-1].append(value_312)
                                                                                        local_t2p_l72_8a8b358134_312 = value_312
                                                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_312)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_314 = local_t2p_l72_8a8b358134_312
                                                                                        value_315 = _Cell(value_314)
                                                                                        _stmt_stack[-1].append(value_315)
                                                                                        value_316 = "push"
                                                                                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                                                                                        _stmt_stack[-1].append(value_317)
                                                                                        value_318 = _Cell(value_317)
                                                                                        _stmt_stack[-1].append(value_318)
                                                                                        value_319 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_315, value_318)
                                                                                        _stmt_stack[-1].append(value_319)
                                                                                        local_t2p_l73_0c46b7f83c_319 = value_319
                                                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_319)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_321 = local_t2p_l72_8a8b358134_312
                                                                                        value_322 = _Cell(value_321)
                                                                                        _stmt_stack[-1].append(value_322)
                                                                                        value_323 = local_t2p_l73_0c46b7f83c_319
                                                                                        value_324 = _Cell(value_323)
                                                                                        _stmt_stack[-1].append(value_324)
                                                                                        value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_322, value_324)
                                                                                        _stmt_stack[-1].append(value_325)
                                                                                        local_t2p_l74_dfd2936577_325 = value_325
                                                                                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_325)
                                                                                    value_327 = local_t2p_l74_dfd2936577_325
                                                                                    value_328 = _Cell(value_327)
                                                                                    _stmt_stack[-1].append(value_328)
                                                                                    value_329 = local_t2p_l72_8a8b358134_312
                                                                                    value_330 = _Cell(value_329)
                                                                                    _stmt_stack[-1].append(value_330)
                                                                                    value_331 = local_t2p_l73_0c46b7f83c_319
                                                                                    value_332 = _Cell(value_331)
                                                                                    _stmt_stack[-1].append(value_332)
                                                                                    def value_333():
                                                                                        nonlocal local_t2p_l56_3eec12e389_102
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_334 = local_t2p_l46_1d7e83e9bb_5.get()
                                                                                                value_335 = _Cell(value_334)
                                                                                                value_336 = _Vector([value_335], 1)
                                                                                                local_t2p_l75_8904cfc5f1_336 = _roots.bind(_Cell(value_336))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_338 = _roots.keep(local_t2p_l75_8904cfc5f1_336)
                                                                                            value_339 = value_338
                                                                                        return value_339
                                                                                    value_340 = _roots.keep(value_333())
                                                                                    value_341 = _Cell(value_340)
                                                                                    _stmt_stack[-1].append(value_341)
                                                                                    value_342 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_328, value_330, value_332, value_341)
                                                                                    _stmt_stack[-1].append(value_342)
                                                                                    value_343 = value_342
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_344 = local_t2p_l47_e24738c294_9.get()
                                                                                _stmt_stack[-1].append(value_344)
                                                                                value_345 = _Cell(value_344)
                                                                                _stmt_stack[-1].append(value_345)
                                                                                value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345)
                                                                                _stmt_stack[-1].append(value_346)
                                                                                local_t2p_l76_7abea40ec6_346 = value_346
                                                                                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_346)
                                                                            with _roots.heap.statement_context:
                                                                                value_348 = local_t2p_l76_7abea40ec6_346
                                                                                value_349 = _Cell(value_348)
                                                                                _stmt_stack[-1].append(value_349)
                                                                                value_350 = "push"
                                                                                value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_350,))
                                                                                _stmt_stack[-1].append(value_351)
                                                                                value_352 = _Cell(value_351)
                                                                                _stmt_stack[-1].append(value_352)
                                                                                value_353 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_349, value_352)
                                                                                _stmt_stack[-1].append(value_353)
                                                                                local_t2p_l77_93acd82ba8_353 = value_353
                                                                                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_353)
                                                                            with _roots.heap.statement_context:
                                                                                value_355 = local_t2p_l76_7abea40ec6_346
                                                                                value_356 = _Cell(value_355)
                                                                                _stmt_stack[-1].append(value_356)
                                                                                value_357 = local_t2p_l77_93acd82ba8_353
                                                                                value_358 = _Cell(value_357)
                                                                                _stmt_stack[-1].append(value_358)
                                                                                value_359 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_356, value_358)
                                                                                _stmt_stack[-1].append(value_359)
                                                                                local_t2p_l78_74f2c69a00_359 = value_359
                                                                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_359)
                                                                            value_361 = local_t2p_l78_74f2c69a00_359
                                                                            value_362 = _Cell(value_361)
                                                                            _stmt_stack[-1].append(value_362)
                                                                            value_363 = local_t2p_l76_7abea40ec6_346
                                                                            value_364 = _Cell(value_363)
                                                                            _stmt_stack[-1].append(value_364)
                                                                            value_365 = local_t2p_l77_93acd82ba8_353
                                                                            value_366 = _Cell(value_365)
                                                                            _stmt_stack[-1].append(value_366)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_367 = local_t2p_l51_495981ac44_62.get()
                                                                                    _stmt_stack[-1].append(value_367)
                                                                                    value_368 = _Cell(value_367)
                                                                                    _stmt_stack[-1].append(value_368)
                                                                                    value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                                                                                    _stmt_stack[-1].append(value_369)
                                                                                    value_370 = _Cell(value_369)
                                                                                    _stmt_stack[-1].append(value_370)
                                                                                    value_371 = 32.0
                                                                                    value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_371,))
                                                                                    _stmt_stack[-1].append(value_372)
                                                                                    value_373 = _Cell(value_372)
                                                                                    _stmt_stack[-1].append(value_373)
                                                                                    value_374 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_370, value_373)
                                                                                    _stmt_stack[-1].append(value_374)
                                                                                    value_375 = _Cell(value_374)
                                                                                    _stmt_stack[-1].append(value_375)
                                                                                    value_376 = _roots.keep(_Vector([value_375], 1))
                                                                                    local_t2p_l79_e582939d8a_376 = _roots.bind(_Cell(value_376))
                                                                                value_378 = _roots.keep(local_t2p_l79_e582939d8a_376)
                                                                                value_379 = value_378
                                                                            value_380 = _Cell(value_379)
                                                                            _stmt_stack[-1].append(value_380)
                                                                            value_381 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_362, value_364, value_366, value_380)
                                                                            _stmt_stack[-1].append(value_381)
                                                                            value_382 = value_381
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_383 = 1.0
                                                                            value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_383,))
                                                                            local_t2p_l80_57d75c6e32_384 = value_384
                                                                            _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_384)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_386 = local_t2p_l48_6e13c3f6c3_13.get()
                                                                            _stmt_stack[-1].append(value_386)
                                                                            value_387 = _Cell(value_386)
                                                                            _stmt_stack[-1].append(value_387)
                                                                            value_388 = local_t2p_l80_57d75c6e32_384
                                                                            value_389 = _Cell(value_388)
                                                                            _stmt_stack[-1].append(value_389)
                                                                            value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_387, value_389)
                                                                        value_391 = local_t2p_l80_57d75c6e32_384
                                                                        value_392 = value_391
                                                                    value_393 = _roots.keep(value_392)
                                                        else:
                                                            pass
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_394 = local_t2p_l56_3eec12e389_102
                                                if value_394:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_395 = local_t2p_l51_495981ac44_62.get()
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = _Cell(value_395)
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                                                                _stmt_stack[-1].append(value_397)
                                                                value_398 = _Cell(value_397)
                                                                _stmt_stack[-1].append(value_398)
                                                                value_399 = 97.0
                                                                value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_399,))
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = _Cell(value_400)
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = _Cell("Ge")
                                                                _stmt_stack[-1].append(value_402)
                                                                value_403 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_398, value_401, value_402)
                                                                value_404 = value_403
                                                                value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_404,))
                                                                _stmt_stack[-1].append(value_405)
                                                                local_t2p_l81_ac80d6242e_405 = value_405
                                                                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_405)
                                                            value_407 = local_t2p_l81_ac80d6242e_405
                                                            value_408 = _Cell(value_407)
                                                            _stmt_stack[-1].append(value_408)
                                                            value_409 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_408)
                                                            if value_409:
                                                                value_411 = local_t2p_l51_495981ac44_62.get()
                                                                _stmt_stack[-1].append(value_411)
                                                                value_412 = _Cell(value_411)
                                                                _stmt_stack[-1].append(value_412)
                                                                value_413 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_412)
                                                                _stmt_stack[-1].append(value_413)
                                                                value_414 = _Cell(value_413)
                                                                _stmt_stack[-1].append(value_414)
                                                                value_415 = 122.0
                                                                value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_415,))
                                                                _stmt_stack[-1].append(value_416)
                                                                value_417 = _Cell(value_416)
                                                                _stmt_stack[-1].append(value_417)
                                                                value_418 = _Cell("Le")
                                                                _stmt_stack[-1].append(value_418)
                                                                value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_414, value_417, value_418)
                                                                value_420 = value_419
                                                                value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_420,))
                                                                _stmt_stack[-1].append(value_421)
                                                                value_410 = value_421
                                                            else:
                                                                value_422 = local_t2p_l81_ac80d6242e_405
                                                                value_410 = value_422
                                                            value_423 = _roots.keep(value_410)
                                                        value_424 = _Cell(value_423)
                                                        _stmt_stack[-1].append(value_424)
                                                        value_425 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_424)
                                                        if value_425:
                                                            try:
                                                                local_t2p_l56_3eec12e389_102 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_426 = local_t2p_l47_e24738c294_9.get()
                                                                        _stmt_stack[-1].append(value_426)
                                                                        value_427 = _Cell(value_426)
                                                                        _stmt_stack[-1].append(value_427)
                                                                        value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427)
                                                                        _stmt_stack[-1].append(value_428)
                                                                        local_t2p_l82_620cd159b2_428 = value_428
                                                                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_428)
                                                                    with _roots.heap.statement_context:
                                                                        value_430 = local_t2p_l82_620cd159b2_428
                                                                        value_431 = _Cell(value_430)
                                                                        _stmt_stack[-1].append(value_431)
                                                                        value_432 = "push"
                                                                        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                                                                        _stmt_stack[-1].append(value_433)
                                                                        value_434 = _Cell(value_433)
                                                                        _stmt_stack[-1].append(value_434)
                                                                        value_435 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_431, value_434)
                                                                        _stmt_stack[-1].append(value_435)
                                                                        local_t2p_l83_8862fa430a_435 = value_435
                                                                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_435)
                                                                    with _roots.heap.statement_context:
                                                                        value_437 = local_t2p_l82_620cd159b2_428
                                                                        value_438 = _Cell(value_437)
                                                                        _stmt_stack[-1].append(value_438)
                                                                        value_439 = local_t2p_l83_8862fa430a_435
                                                                        value_440 = _Cell(value_439)
                                                                        _stmt_stack[-1].append(value_440)
                                                                        value_441 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_438, value_440)
                                                                        _stmt_stack[-1].append(value_441)
                                                                        local_t2p_l84_b80febd6a6_441 = value_441
                                                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_441)
                                                                    value_443 = local_t2p_l84_b80febd6a6_441
                                                                    value_444 = _Cell(value_443)
                                                                    _stmt_stack[-1].append(value_444)
                                                                    value_445 = local_t2p_l82_620cd159b2_428
                                                                    value_446 = _Cell(value_445)
                                                                    _stmt_stack[-1].append(value_446)
                                                                    value_447 = local_t2p_l83_8862fa430a_435
                                                                    value_448 = _Cell(value_447)
                                                                    _stmt_stack[-1].append(value_448)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_449 = local_t2p_l51_495981ac44_62.get()
                                                                            _stmt_stack[-1].append(value_449)
                                                                            value_450 = _Cell(value_449)
                                                                            _stmt_stack[-1].append(value_450)
                                                                            value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450)
                                                                            _stmt_stack[-1].append(value_451)
                                                                            value_452 = _Cell(value_451)
                                                                            _stmt_stack[-1].append(value_452)
                                                                            value_453 = _roots.keep(_Vector([value_452], 1))
                                                                            local_t2p_l85_d19e62c43f_453 = _roots.bind(_Cell(value_453))
                                                                        value_455 = _roots.keep(local_t2p_l85_d19e62c43f_453)
                                                                        value_456 = value_455
                                                                    value_457 = _Cell(value_456)
                                                                    _stmt_stack[-1].append(value_457)
                                                                    value_458 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_444, value_446, value_448, value_457)
                                                                    _stmt_stack[-1].append(value_458)
                                                                    value_459 = value_458
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_460 = 2.0
                                                                            value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_460,))
                                                                            local_t2p_l86_e42fdd540d_461 = value_461
                                                                            _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_461)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_463 = local_t2p_l48_6e13c3f6c3_13.get()
                                                                            _stmt_stack[-1].append(value_463)
                                                                            value_464 = _Cell(value_463)
                                                                            _stmt_stack[-1].append(value_464)
                                                                            value_465 = local_t2p_l86_e42fdd540d_461
                                                                            value_466 = _Cell(value_465)
                                                                            _stmt_stack[-1].append(value_466)
                                                                            value_467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_464, value_466)
                                                                        value_468 = local_t2p_l86_e42fdd540d_461
                                                                        value_469 = value_468
                                                                    value_470 = _roots.keep(value_469)
                                                        else:
                                                            pass
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_471 = local_t2p_l56_3eec12e389_102
                                                if value_471:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_472 = local_t2p_l45_43479e4ff3_4.get()
                                                                local_t2p_l87_b8501ed3b0_472 = value_472
                                                                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_472)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_474 = local_t2p_l87_b8501ed3b0_472
                                                                value_475 = _Cell(value_474)
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = "includes"
                                                                value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_476,))
                                                                _stmt_stack[-1].append(value_477)
                                                                value_478 = _Cell(value_477)
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_475, value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                local_t2p_l88_53a4f681e3_479 = value_479
                                                                _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_479)
                                                            with _roots.heap.statement_context:
                                                                value_481 = local_t2p_l87_b8501ed3b0_472
                                                                value_482 = _Cell(value_481)
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = local_t2p_l88_53a4f681e3_479
                                                                value_484 = _Cell(value_483)
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_482, value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                local_t2p_l89_8ab40717a2_485 = value_485
                                                                _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_485)
                                                            value_487 = local_t2p_l89_8ab40717a2_485
                                                            value_488 = _Cell(value_487)
                                                            _stmt_stack[-1].append(value_488)
                                                            value_489 = local_t2p_l87_b8501ed3b0_472
                                                            value_490 = _Cell(value_489)
                                                            _stmt_stack[-1].append(value_490)
                                                            value_491 = local_t2p_l88_53a4f681e3_479
                                                            value_492 = _Cell(value_491)
                                                            _stmt_stack[-1].append(value_492)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_493 = local_t2p_l51_495981ac44_62.get()
                                                                    _stmt_stack[-1].append(value_493)
                                                                    value_494 = _Cell(value_493)
                                                                    _stmt_stack[-1].append(value_494)
                                                                    value_495 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_494)
                                                                    _stmt_stack[-1].append(value_495)
                                                                    value_496 = _Cell(value_495)
                                                                    _stmt_stack[-1].append(value_496)
                                                                    value_497 = _roots.keep(_Vector([value_496], 1))
                                                                    local_t2p_l90_7eadb0def4_497 = _roots.bind(_Cell(value_497))
                                                                value_499 = _roots.keep(local_t2p_l90_7eadb0def4_497)
                                                                value_500 = value_499
                                                            value_501 = _Cell(value_500)
                                                            _stmt_stack[-1].append(value_501)
                                                            value_502 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_488, value_490, value_492, value_501)
                                                            _stmt_stack[-1].append(value_502)
                                                            value_503 = value_502
                                                        value_504 = _Cell(value_503)
                                                        _stmt_stack[-1].append(value_504)
                                                        value_505 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_504)
                                                        if value_505:
                                                            try:
                                                                local_t2p_l56_3eec12e389_102 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_506 = local_t2p_l48_6e13c3f6c3_13.get()
                                                                _stmt_stack[-1].append(value_506)
                                                                value_507 = _Cell(value_506)
                                                                _stmt_stack[-1].append(value_507)
                                                                value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507)
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = _Cell(value_508)
                                                                _stmt_stack[-1].append(value_509)
                                                                value_510 = 0.0
                                                                value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_510,))
                                                                _stmt_stack[-1].append(value_511)
                                                                value_512 = _Cell(value_511)
                                                                _stmt_stack[-1].append(value_512)
                                                                value_513 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_509, value_512)
                                                                value_514 = not (value_513)
                                                                value_515 = value_514
                                                                value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_515,))
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = _Cell(value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_517)
                                                                if value_518:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_519 = local_t2p_l47_e24738c294_9.get()
                                                                                _stmt_stack[-1].append(value_519)
                                                                                value_520 = _Cell(value_519)
                                                                                _stmt_stack[-1].append(value_520)
                                                                                value_521 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_520)
                                                                                _stmt_stack[-1].append(value_521)
                                                                                local_t2p_l91_73f9084c56_521 = value_521
                                                                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_521)
                                                                            with _roots.heap.statement_context:
                                                                                value_523 = local_t2p_l91_73f9084c56_521
                                                                                value_524 = _Cell(value_523)
                                                                                _stmt_stack[-1].append(value_524)
                                                                                value_525 = "push"
                                                                                value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_525,))
                                                                                _stmt_stack[-1].append(value_526)
                                                                                value_527 = _Cell(value_526)
                                                                                _stmt_stack[-1].append(value_527)
                                                                                value_528 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_524, value_527)
                                                                                _stmt_stack[-1].append(value_528)
                                                                                local_t2p_l92_887e886a3b_528 = value_528
                                                                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_528)
                                                                            with _roots.heap.statement_context:
                                                                                value_530 = local_t2p_l91_73f9084c56_521
                                                                                value_531 = _Cell(value_530)
                                                                                _stmt_stack[-1].append(value_531)
                                                                                value_532 = local_t2p_l92_887e886a3b_528
                                                                                value_533 = _Cell(value_532)
                                                                                _stmt_stack[-1].append(value_533)
                                                                                value_534 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_531, value_533)
                                                                                _stmt_stack[-1].append(value_534)
                                                                                local_t2p_l93_bae8f70828_534 = value_534
                                                                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_534)
                                                                            value_536 = local_t2p_l93_bae8f70828_534
                                                                            value_537 = _Cell(value_536)
                                                                            _stmt_stack[-1].append(value_537)
                                                                            value_538 = local_t2p_l91_73f9084c56_521
                                                                            value_539 = _Cell(value_538)
                                                                            _stmt_stack[-1].append(value_539)
                                                                            value_540 = local_t2p_l92_887e886a3b_528
                                                                            value_541 = _Cell(value_540)
                                                                            _stmt_stack[-1].append(value_541)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_542 = local_t2p_l46_1d7e83e9bb_5.get()
                                                                                    value_543 = _Cell(value_542)
                                                                                    value_544 = _Vector([value_543], 1)
                                                                                    local_t2p_l94_457d2acd90_544 = _roots.bind(_Cell(value_544))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_546 = _roots.keep(local_t2p_l94_457d2acd90_544)
                                                                                value_547 = value_546
                                                                            value_548 = _Cell(value_547)
                                                                            _stmt_stack[-1].append(value_548)
                                                                            value_549 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_537, value_539, value_541, value_548)
                                                                            _stmt_stack[-1].append(value_549)
                                                                            value_550 = value_549
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_551 = 0.0
                                                                            value_552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_551,))
                                                                            local_t2p_l95_83189293b8_552 = value_552
                                                                            _roots.scopes[-1].append(local_t2p_l95_83189293b8_552)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_554 = local_t2p_l48_6e13c3f6c3_13.get()
                                                                            _stmt_stack[-1].append(value_554)
                                                                            value_555 = _Cell(value_554)
                                                                            _stmt_stack[-1].append(value_555)
                                                                            value_556 = local_t2p_l95_83189293b8_552
                                                                            value_557 = _Cell(value_556)
                                                                            _stmt_stack[-1].append(value_557)
                                                                            value_558 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_555, value_557)
                                                                        value_559 = local_t2p_l95_83189293b8_552
                                                                        value_560 = value_559
                                                                    value_561 = _roots.keep(value_560)
                                                        else:
                                                            pass
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_562 = local_t2p_l56_3eec12e389_102
                                                if value_562:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_563 = local_t2p_l47_e24738c294_9.get()
                                                                _stmt_stack[-1].append(value_563)
                                                                value_564 = _Cell(value_563)
                                                                _stmt_stack[-1].append(value_564)
                                                                value_565 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_564)
                                                                _stmt_stack[-1].append(value_565)
                                                                local_t2p_l96_15cb31a92e_565 = value_565
                                                                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_565)
                                                            with _roots.heap.statement_context:
                                                                value_567 = local_t2p_l96_15cb31a92e_565
                                                                value_568 = _Cell(value_567)
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = "push"
                                                                value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = _Cell(value_570)
                                                                _stmt_stack[-1].append(value_571)
                                                                value_572 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_568, value_571)
                                                                _stmt_stack[-1].append(value_572)
                                                                local_t2p_l97_710aa6b62f_572 = value_572
                                                                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_572)
                                                            with _roots.heap.statement_context:
                                                                value_574 = local_t2p_l96_15cb31a92e_565
                                                                value_575 = _Cell(value_574)
                                                                _stmt_stack[-1].append(value_575)
                                                                value_576 = local_t2p_l97_710aa6b62f_572
                                                                value_577 = _Cell(value_576)
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_575, value_577)
                                                                _stmt_stack[-1].append(value_578)
                                                                local_t2p_l98_fb80d8a83a_578 = value_578
                                                                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_578)
                                                            value_580 = local_t2p_l98_fb80d8a83a_578
                                                            value_581 = _Cell(value_580)
                                                            _stmt_stack[-1].append(value_581)
                                                            value_582 = local_t2p_l96_15cb31a92e_565
                                                            value_583 = _Cell(value_582)
                                                            _stmt_stack[-1].append(value_583)
                                                            value_584 = local_t2p_l97_710aa6b62f_572
                                                            value_585 = _Cell(value_584)
                                                            _stmt_stack[-1].append(value_585)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_586 = local_t2p_l51_495981ac44_62.get()
                                                                    _stmt_stack[-1].append(value_586)
                                                                    value_587 = _Cell(value_586)
                                                                    _stmt_stack[-1].append(value_587)
                                                                    value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_587)
                                                                    _stmt_stack[-1].append(value_588)
                                                                    value_589 = _Cell(value_588)
                                                                    _stmt_stack[-1].append(value_589)
                                                                    value_590 = _roots.keep(_Vector([value_589], 1))
                                                                    local_t2p_l99_92f082e013_590 = _roots.bind(_Cell(value_590))
                                                                value_592 = _roots.keep(local_t2p_l99_92f082e013_590)
                                                                value_593 = value_592
                                                            value_594 = _Cell(value_593)
                                                            _stmt_stack[-1].append(value_594)
                                                            value_595 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_581, value_583, value_585, value_594)
                                                            _stmt_stack[-1].append(value_595)
                                                            value_596 = value_595
                                                else:
                                                    pass
                                        value_102()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_597 = local_t2p_l50_a93244f920_33.get()
                                    _stmt_stack[-1].append(value_597)
                                    value_598 = _Cell(value_597)
                                    _stmt_stack[-1].append(value_598)
                                    value_599 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_598)
                                    _stmt_stack[-1].append(value_599)
                                    local_t2p_l50_a93244f920_33.value = value_599
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_600 = local_t2p_l50_a93244f920_33.get()
                                            _stmt_stack[-1].append(value_600)
                                            value_601 = _Cell(value_600)
                                            _stmt_stack[-1].append(value_601)
                                            value_602 = _Cell("i")
                                            _stmt_stack[-1].append(value_602)
                                            value_603 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_601, value_602)
                                            _stmt_stack[-1].append(value_603)
                                            value_604 = _Cell(value_603)
                                            _stmt_stack[-1].append(value_604)
                                            value_605 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_604)
                                            _stmt_stack[-1].append(value_605)
                                            local_t2p_l100_b145b592de_605 = value_605
                                            _roots.scopes[-1].append(local_t2p_l100_b145b592de_605)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_607 = local_t2p_l100_b145b592de_605
                                            value_608 = _Cell(value_607)
                                            _stmt_stack[-1].append(value_608)
                                            value_609 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_609)
                                            value_610 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_608, value_609)
                                            _stmt_stack[-1].append(value_610)
                                            local_t2p_l101_11840e347f_610 = value_610
                                            _roots.scopes[-1].append(local_t2p_l101_11840e347f_610)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_612 = local_t2p_l50_a93244f920_33.get()
                                            _stmt_stack[-1].append(value_612)
                                            value_613 = _Cell(value_612)
                                            _stmt_stack[-1].append(value_613)
                                            value_614 = local_t2p_l101_11840e347f_610
                                            value_615 = _Cell(value_614)
                                            _stmt_stack[-1].append(value_615)
                                            value_616 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_613, value_615)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_617 = local_t2p_l100_b145b592de_605
                                        value_618 = value_617
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_619 = _Cell("String")
                        _stmt_stack[-1].append(value_619)
                        value_620 = _Cell(True)
                        _stmt_stack[-1].append(value_620)
                        value_621 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_619, value_620)
                        _stmt_stack[-1].append(value_621)
                        local_t2p_l102_cfdbf1cea5_621 = value_621
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_621)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_623 = local_t2p_l102_cfdbf1cea5_621
                        value_624 = _Cell(value_623)
                        _stmt_stack[-1].append(value_624)
                        value_625 = "fromCharCode"
                        value_626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_625,))
                        _stmt_stack[-1].append(value_626)
                        value_627 = _Cell(value_626)
                        _stmt_stack[-1].append(value_627)
                        value_628 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_624, value_627)
                        _stmt_stack[-1].append(value_628)
                        local_t2p_l103_c6600a5705_628 = value_628
                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_628)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_630 = local_t2p_l102_cfdbf1cea5_621
                        value_631 = _Cell(value_630)
                        _stmt_stack[-1].append(value_631)
                        value_632 = local_t2p_l103_c6600a5705_628
                        value_633 = _Cell(value_632)
                        _stmt_stack[-1].append(value_633)
                        value_634 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_631, value_633)
                        _stmt_stack[-1].append(value_634)
                        local_t2p_l104_7e36effbcb_634 = value_634
                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_634)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_636 = local_t2p_l104_7e36effbcb_634
                    value_637 = _Cell(value_636)
                    _stmt_stack[-1].append(value_637)
                    value_638 = local_t2p_l102_cfdbf1cea5_621
                    value_639 = _Cell(value_638)
                    _stmt_stack[-1].append(value_639)
                    value_640 = local_t2p_l103_c6600a5705_628
                    value_641 = _Cell(value_640)
                    _stmt_stack[-1].append(value_641)
                    with _roots.heap.scope_context:
                        try:
                            value_642 = _Vector([], 0)
                            local_t2p_l105_94afa48e74_642 = _roots.bind(_Cell(value_642))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_644 = _roots.keep(local_t2p_l105_94afa48e74_642)
                            value_645 = _Cell(value_644)
                            _stmt_stack[-1].append(value_645)
                            value_646 = local_t2p_l47_e24738c294_9.get()
                            _stmt_stack[-1].append(value_646)
                            value_647 = _Cell(value_646)
                            _stmt_stack[-1].append(value_647)
                            value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_647)
                            _stmt_stack[-1].append(value_648)
                            value_649 = _Cell(value_648)
                            _stmt_stack[-1].append(value_649)
                            value_650 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_645, value_649)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_651 = _roots.keep(local_t2p_l105_94afa48e74_642)
                        value_652 = value_651
                    value_653 = _Cell(value_652)
                    _stmt_stack[-1].append(value_653)
                    value_654 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_637, value_639, value_641, value_653)
                    _stmt_stack[-1].append(value_654)
                    value_655 = value_654
                _roots.operands[0].append(value_655)
                return value_655
            except (_Return, _Thrown) as _stmt_error:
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
                value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_656)
                return value_656
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d = False
def fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d"
    global _linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("vendor_cosmokit_src_string_ts:555")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("tokenize")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(3.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l109_9cb708f1bd_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = 45.0
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
                                value_22 = _Cell(value_21)
                                value_23 = 95.0
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                                value_25 = _Cell(value_24)
                                value_26 = _Vector([value_22, value_25], 2)
                                local_t2p_l110_ea352cdc7a_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l110_ea352cdc7a_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = 45.0
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_19, value_32, value_35], 3))
                        local_t2p_l111_90fcc95819_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l111_90fcc95819_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("tokenize")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_40, value_41, value_42)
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
            try:
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_44)
                return value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4 = False
def fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4"
    global _linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4 = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("vendor_cosmokit_src_string_ts:555")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("tokenize")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(3.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l115_7d3eede67d_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = 45.0
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
                                value_22 = _Cell(value_21)
                                value_23 = 95.0
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                                value_25 = _Cell(value_24)
                                value_26 = _Vector([value_22, value_25], 2)
                                local_t2p_l116_1b5eaeac14_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l116_1b5eaeac14_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = 95.0
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_19, value_32, value_35], 3))
                        local_t2p_l117_eddef7ff3e_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l117_eddef7ff3e_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("tokenize")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_40, value_41, value_42)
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
            try:
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_44)
                return value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc = False
def fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc"
    global _linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6d08b650da
    if not _linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc = True
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l121_e79894b9e9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "string"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = not (value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = "["
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l121_e79894b9e9_3.get()
                                local_t2p_l122_6062ad4e09_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_23)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l122_6062ad4e09_23
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = "toString"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l123_b768544202_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l123_b768544202_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l122_6062ad4e09_23
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l123_b768544202_30
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l124_90f030d837_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l124_90f030d837_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = local_t2p_l124_90f030d837_36
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l122_6062ad4e09_23
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l123_b768544202_30
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = _Vector([], 0)
                                    local_t2p_l125_dfc203f750_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l125_dfc203f750_44)
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = "]"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_53, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_22, value_58)
                        _stmt_stack[-1].append(value_59)
                        _roots.operands[0].append(value_59)
                        return value_59
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_60 = _Cell("/^[a-z_$][\\w$]*$/i")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l126_a538c967b7_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l126_a538c967b7_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = "test"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l127_ca7e0756c7_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l126_a538c967b7_61
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l127_ca7e0756c7_68
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l128_3a025aedb1_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = local_t2p_l128_3a025aedb1_74
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l126_a538c967b7_61
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l127_ca7e0756c7_68
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    with _roots.heap.scope_context:
                        try:
                            value_82 = local_t2p_l121_e79894b9e9_3.get()
                            value_83 = _Cell(value_82)
                            value_84 = _Vector([value_83], 1)
                            local_t2p_l129_56603719a4_84 = _roots.bind(_Cell(value_84))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_86 = _roots.keep(local_t2p_l129_56603719a4_84)
                        value_87 = value_86
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                if value_92:
                    value_94 = "."
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l121_e79894b9e9_3.get()
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = ""
                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                    _stmt_stack[-1].append(value_102)
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_100, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_96, value_105)
                    _stmt_stack[-1].append(value_106)
                    value_93 = value_106
                else:
                    value_107 = "["
                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                    _stmt_stack[-1].append(value_108)
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = _Cell("JSON")
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_110, value_111)
                            _stmt_stack[-1].append(value_112)
                            local_t2p_l130_57da4bd172_112 = value_112
                            _roots.scopes[-1].append(local_t2p_l130_57da4bd172_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_114 = local_t2p_l130_57da4bd172_112
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = "stringify"
                            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_115, value_118)
                            _stmt_stack[-1].append(value_119)
                            local_t2p_l131_8161343142_119 = value_119
                            _roots.scopes[-1].append(local_t2p_l131_8161343142_119)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_121 = local_t2p_l130_57da4bd172_112
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = local_t2p_l131_8161343142_119
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_122, value_124)
                            _stmt_stack[-1].append(value_125)
                            local_t2p_l132_5f21fb8a24_125 = value_125
                            _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_125)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_127 = local_t2p_l132_5f21fb8a24_125
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l130_57da4bd172_112
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l131_8161343142_119
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        with _roots.heap.scope_context:
                            try:
                                value_133 = local_t2p_l121_e79894b9e9_3.get()
                                value_134 = _Cell(value_133)
                                value_135 = _Vector([value_134], 1)
                                local_t2p_l133_93c8fd8dd5_135 = _roots.bind(_Cell(value_135))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_137 = _roots.keep(local_t2p_l133_93c8fd8dd5_135)
                            value_138 = value_137
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_128, value_130, value_132, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = value_140
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = "]"
                    value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                    _stmt_stack[-1].append(value_146)
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_144, value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_109, value_149)
                    _stmt_stack[-1].append(value_150)
                    value_93 = value_150
                _roots.operands[0].append(value_93)
                return value_93
            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_151)
                return value_151
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16 = False
def fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16"
    global _linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6d08b650da
    if not _linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16 = True
    with state._heap.frame(state, (local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l137_81d478ef98_3.get()
                        local_t2p_l138_ca7e7b6362_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l138_ca7e7b6362_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "replace"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l139_5521bc3a57_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l138_ca7e7b6362_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l139_5521bc3a57_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l140_e536a2cffc_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l140_e536a2cffc_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l138_ca7e7b6362_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l139_5521bc3a57_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = _Cell("/\\/$/")
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = ""
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_28, value_31], 2))
                            local_t2p_l141_870182163f_32 = _roots.bind(_Cell(value_32))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l141_870182163f_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_36)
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

_linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d = False
def fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d"
    global _linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l145_0cd52f4c23_3.get()
                        local_t2p_l146_e0c98ecf34_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l146_e0c98ecf34_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "startsWith"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l147_f90dc91665_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l147_f90dc91665_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l146_e0c98ecf34_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l147_f90dc91665_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l148_6d4368a803_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l148_6d4368a803_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l146_e0c98ecf34_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l147_f90dc91665_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = "/"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l149_a3697c3e83_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l149_a3697c3e83_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                value_38 = not (value_37)
                value_39 = value_38
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                if value_42:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_43 = "/"
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l145_0cd52f4c23_3.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_45, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l150_e87f8ce08f_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_48)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_50 = local_t2p_l150_e87f8ce08f_48
                                    local_t2p_l145_0cd52f4c23_3.value = value_50
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_51 = local_t2p_l150_e87f8ce08f_48
                                value_52 = value_51
                            value_53 = _roots.keep(value_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = _Cell("vendor_cosmokit_src_string_ts:3673")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("trimSlash")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(1.0)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                def value_60():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_60()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334), (state, ))
                value_61 = _roots.keep(value_60())
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_54, value_55, value_56, value_57, value_58, value_59, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l145_0cd52f4c23_3.get()
                        value_68 = _Cell(value_67)
                        value_69 = _Vector([value_68], 1)
                        local_t2p_l151_9fc4f6207a_69 = _roots.bind(_Cell(value_69))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = _roots.keep(local_t2p_l151_9fc4f6207a_69)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("trimSlash")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_64, value_66, value_73, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce, unit_8bbb157562b1, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_string_ts_camelize_1_8c52325fff.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("vendor_cosmokit_src_string_ts:393")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("camelCase")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_3, value_4, value_5, value_6, value_7, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = state.global_vendor_cosmokit_src_string_ts_hyphenate__23a0a28380.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("vendor_cosmokit_src_string_ts:1551")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("paramCase")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_23()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_17, value_18, value_19, value_20, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l152_3241db987f_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l152_3241db987f_1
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("capitalize")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("capitalize_66")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("uncapitalize")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("uncapitalize_222")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370(state)
                    def clone():
                        return value_14()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("camelCase")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("camelCase_393")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63(state)
                    def clone():
                        return value_23()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("paramCase")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("paramCase_1551")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147(state)
                    def clone():
                        return value_32()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("snakeCase")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("snakeCase_1694")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e(state)
                    def clone():
                        return value_41()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("camelize")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("camelize_1816")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197(state)
                    def clone():
                        return value_50()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("hyphenate")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("hyphenate_1888")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe(state)
                    def clone():
                        return value_59()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("formatProperty")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("formatProperty_3429")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09(state)
                    def clone():
                        return value_68()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("trimSlash")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("trimSlash_3673")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53(state)
                    def clone():
                        return value_77()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("sanitize")
                _stmt_stack[-1].append(value_82)
                value_83 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("sanitize_3819")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4(state)
                    def clone():
                        return value_86()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_82, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90], 10))
                local_t2p_l153_32630c5be0_91 = _roots.bind(_Cell(value_91))
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l153_32630c5be0_91
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l154_d6377fcd0c_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l154_d6377fcd0c_1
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f = False
def fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f = True
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_5 = local_t2p_l158_d72a5b5a82_3.get()
                                local_t2p_l159_6525af1b89_5 = value_5
                                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_5)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l159_6525af1b89_5
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = "slice"
                                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l160_dba3228c45_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l160_dba3228c45_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l159_6525af1b89_5
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l160_dba3228c45_12
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l161_56399994a4_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l161_56399994a4_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = local_t2p_l161_56399994a4_18
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l159_6525af1b89_5
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l160_dba3228c45_12
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            with _roots.heap.scope_context:
                                try:
                                    value_26 = 1.0
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                                    value_28 = _Cell(value_27)
                                    value_29 = _Vector([value_28], 1)
                                    local_t2p_l162_8080691cd2_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l162_8080691cd2_29)
                                value_32 = value_31
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = value_34
                        local_t2p_l163_2b47db7f96_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l163_2b47db7f96_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = "toUpperCase"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l164_eedf7b2887_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l163_2b47db7f96_35
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l164_eedf7b2887_42
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l165_e9f40e69ab_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l165_e9f40e69ab_48
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l163_2b47db7f96_35
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l164_eedf7b2887_42
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l166_17780fbaaa_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l166_17780fbaaa_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50 = True
    with state._heap.frame(state, (local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l167_539316a31d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l168_b0cb593167_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54 = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l172_329f1406cf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l171_a234491217_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74 = True
    with state._heap.frame(state, (local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l176_e12fe5541c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l178_3fae759af4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l175_9a4619eb6b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l178_3fae759af4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf = True
    with state._heap.frame(state, (local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l180_1b5db7117d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l179_3f91bb9e57_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334 = True
    with state._heap.frame(state, (local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l184_b59a86a168_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l186_9ff616a9ae_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l183_c8ce4b4dfb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l186_9ff616a9ae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76 = True
    with state._heap.frame(state, (local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l188_42f5e9db0d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l190_f685e4f0ec_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l187_a8ac76b31e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l190_f685e4f0ec_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6(state, value_6, value_8, value_10, value_15)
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

def fn_vendor_cosmokit_src_string_ts_t2p_module_90c1ce3797(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_90c1ce3797"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:66")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("capitalize")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76), (state, ))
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db = True
    with state._heap.frame(state, (local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l192_b4c235048b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l194_cfeac37c04_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l191_cb775d94fb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l194_cfeac37c04_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:222")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("uncapitalize")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db), (state, ))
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:393")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("camelCase")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74), (state, ))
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:1551")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("paramCase")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf), (state, ))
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e = True
    with state._heap.frame(state, (local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l196_c7afb23433_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l198_da5bf2b888_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l195_c327a541d6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l198_da5bf2b888_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:1694")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("snakeCase")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e), (state, ))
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

def fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_string_ts_camelize_1_8c52325fff.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_string_ts_hyphenate__23a0a28380.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, local_t2p_l202_29620d5fd4_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7 = True
    with state._heap.frame(state, (local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, local_t2p_l202_29620d5fd4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l200_41909c15b8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l202_29620d5fd4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l202_29620d5fd4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:3429")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("formatProperty")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7), (state, ))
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:3673")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("trimSlash")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334), (state, ))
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865 = True
    with state._heap.frame(state, (local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l204_5d2babe075_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l206_5d7f623191_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l203_4e0e49947a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l206_5d7f623191_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_string_ts:3819")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("sanitize")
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
                        return fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865), (state, ))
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

_linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e = False
def fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e"
    global _linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cosmokit/src/string.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd = False
def fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd"
    global _linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("camelize")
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

_linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a = False
def fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a"
    global _linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("hyphenate")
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

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8 = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cosmokit_src_string_ts__initializ_4abd2c5589(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts__initializ_4abd2c5589"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
