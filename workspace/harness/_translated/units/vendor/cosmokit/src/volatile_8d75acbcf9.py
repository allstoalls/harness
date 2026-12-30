# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce = False
def fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l5_b0cb50bf84_4.get()
                        local_t2p_l6_67104717c4_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l6_67104717c4_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l6_67104717c4_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        value_12 = _Cell("Set")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l7_cf2c831fd4_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l7_cf2c831fd4_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_15, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_11 = value_21
                    else:
                        value_22 = local_t2p_l6_67104717c4_6
                        value_11 = value_22
                    value_23 = _roots.keep(value_11)
                local_t2p_l8_73d7c64049_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_26)
                value_28 = value_27
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = "function"
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_30, value_33)
                value_35 = value_34
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = _Cell("TypeError")
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        with _roots.heap.scope_context:
                            try:
                                value_43 = "volatile config cannot contain functions"
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                value_45 = _Cell(value_44)
                                value_46 = _Vector([value_45], 1)
                                local_t2p_l9_48b1474cb7_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l9_48b1474cb7_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_42, value_50)
                        _stmt_stack[-1].append(value_51)
                        raise _Thrown("_exception_e18b50ad06c684", value_51, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_53, value_55)
                        value_57 = value_56
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l10_bfb1783f2d_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l10_bfb1783f2d_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                    if value_62:
                        value_64 = local_t2p_l10_bfb1783f2d_58
                        value_63 = value_64
                    else:
                        value_65 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_66)
                        value_68 = value_67
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "object"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_70, value_73)
                        value_75 = not (value_74)
                        value_76 = value_75
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_63 = value_77
                    value_78 = _roots.keep(value_63)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_81)
                        raise _Return(value_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l8_73d7c64049_23.get()
                        local_t2p_l11_3de17e38ad_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_82)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l11_3de17e38ad_82
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = "has"
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l12_ce5cecb714_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l11_3de17e38ad_82
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l12_ce5cecb714_89
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l13_7c5e0b83ce_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = local_t2p_l13_7c5e0b83ce_95
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l11_3de17e38ad_82
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = local_t2p_l12_ce5cecb714_89
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    with _roots.heap.scope_context:
                        try:
                            value_103 = local_t2p_l4_683efe3e44_3.get()
                            value_104 = _Cell(value_103)
                            value_105 = _Vector([value_104], 1)
                            local_t2p_l14_1e0578a88a_105 = _roots.bind(_Cell(value_105))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_107 = _roots.keep(local_t2p_l14_1e0578a88a_105)
                        value_108 = value_107
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                if value_113:
                    _stmt_stack.append([])
                    try:
                        value_114 = _Cell("TypeError")
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(True)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_114, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        with _roots.heap.scope_context:
                            try:
                                value_118 = "volatile config cannot contain cycles"
                                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                value_120 = _Cell(value_119)
                                value_121 = _Vector([value_120], 1)
                                local_t2p_l15_c11a0aeb31_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l15_c11a0aeb31_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_117, value_125)
                        _stmt_stack[-1].append(value_126)
                        raise _Thrown("_exception_e18b50ad06c684", value_126, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_127 = local_t2p_l8_73d7c64049_23.get()
                        local_t2p_l16_0ee134e0ea_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_127)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l16_0ee134e0ea_127
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = "add"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_130, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l17_abcbcd630c_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_134)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l16_0ee134e0ea_127
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l17_abcbcd630c_134
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_137, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l18_8601e4b9fd_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_140)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = local_t2p_l18_8601e4b9fd_140
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l16_0ee134e0ea_127
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = local_t2p_l17_abcbcd630c_134
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    with _roots.heap.scope_context:
                        try:
                            value_148 = local_t2p_l4_683efe3e44_3.get()
                            value_149 = _Cell(value_148)
                            value_150 = _Vector([value_149], 1)
                            local_t2p_l19_4c1a73dcb3_150 = _roots.bind(_Cell(value_150))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_152 = _roots.keep(local_t2p_l19_4c1a73dcb3_150)
                        value_153 = value_152
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_143, value_145, value_147, value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = value_155
            except (_Return, _Thrown) as _stmt_error:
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
                value_157 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_159 = _Cell("Array")
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(True)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_159, value_160)
                                    _stmt_stack[-1].append(value_161)
                                    local_t2p_l20_414de710bd_161 = value_161
                                    _roots.scopes[-1].append(local_t2p_l20_414de710bd_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_163 = local_t2p_l20_414de710bd_161
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = "isArray"
                                    value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_164, value_167)
                                    _stmt_stack[-1].append(value_168)
                                    local_t2p_l21_5df930dc86_168 = value_168
                                    _roots.scopes[-1].append(local_t2p_l21_5df930dc86_168)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_170 = local_t2p_l20_414de710bd_161
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = local_t2p_l21_5df930dc86_168
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_171, value_173)
                                    _stmt_stack[-1].append(value_174)
                                    local_t2p_l22_ac72df1520_174 = value_174
                                    _roots.scopes[-1].append(local_t2p_l22_ac72df1520_174)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_176 = local_t2p_l22_ac72df1520_174
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = local_t2p_l20_414de710bd_161
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l21_5df930dc86_168
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                with _roots.heap.scope_context:
                                    try:
                                        value_182 = local_t2p_l4_683efe3e44_3.get()
                                        value_183 = _Cell(value_182)
                                        value_184 = _Vector([value_183], 1)
                                        local_t2p_l23_70c7383ef8_184 = _roots.bind(_Cell(value_184))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_186 = _roots.keep(local_t2p_l23_70c7383ef8_184)
                                    value_187 = value_186
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_177, value_179, value_181, value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = value_189
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_191)
                            if value_192:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_193 = _Cell("Object")
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = _Cell(True)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_193, value_194)
                                            _stmt_stack[-1].append(value_195)
                                            local_t2p_l24_80c640f929_195 = value_195
                                            _roots.scopes[-1].append(local_t2p_l24_80c640f929_195)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_197 = local_t2p_l24_80c640f929_195
                                            value_198 = _Cell(value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = "freeze"
                                            value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_198, value_201)
                                            _stmt_stack[-1].append(value_202)
                                            local_t2p_l25_e68f9c066f_202 = value_202
                                            _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_202)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_204 = local_t2p_l24_80c640f929_195
                                            value_205 = _Cell(value_204)
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = local_t2p_l25_e68f9c066f_202
                                            value_207 = _Cell(value_206)
                                            _stmt_stack[-1].append(value_207)
                                            value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_205, value_207)
                                            _stmt_stack[-1].append(value_208)
                                            local_t2p_l26_3953cfda15_208 = value_208
                                            _roots.scopes[-1].append(local_t2p_l26_3953cfda15_208)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_210 = local_t2p_l26_3953cfda15_208
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = local_t2p_l24_80c640f929_195
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = local_t2p_l25_e68f9c066f_202
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        def value_216():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_217 = local_t2p_l4_683efe3e44_3.get()
                                                            local_t2p_l27_bbe1d21ecf_217 = value_217
                                                            _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_217)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_219 = local_t2p_l27_bbe1d21ecf_217
                                                            value_220 = _Cell(value_219)
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = "map"
                                                            value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                                                            _stmt_stack[-1].append(value_222)
                                                            value_223 = _Cell(value_222)
                                                            _stmt_stack[-1].append(value_223)
                                                            value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_220, value_223)
                                                            _stmt_stack[-1].append(value_224)
                                                            local_t2p_l28_fa5f01525c_224 = value_224
                                                            _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_224)
                                                        with _roots.heap.statement_context:
                                                            value_226 = local_t2p_l27_bbe1d21ecf_217
                                                            value_227 = _Cell(value_226)
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = local_t2p_l28_fa5f01525c_224
                                                            value_229 = _Cell(value_228)
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_227, value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            local_t2p_l29_4c5d1997b2_230 = value_230
                                                            _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_230)
                                                        value_232 = local_t2p_l29_4c5d1997b2_230
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = local_t2p_l27_bbe1d21ecf_217
                                                        value_235 = _Cell(value_234)
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = local_t2p_l28_fa5f01525c_224
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_238 = _Cell("")
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = _Cell("")
                                                                _stmt_stack[-1].append(value_240)
                                                                value_241 = _Cell(False)
                                                                _stmt_stack[-1].append(value_241)
                                                                value_242 = _Cell(True)
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = local_t2p_l8_73d7c64049_23.get()
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = _Cell(value_243)
                                                                _stmt_stack[-1].append(value_244)
                                                                def value_245(capture0):
                                                                    def invoke(argument1, argument2, argument3, argument4):
                                                                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                    def clone():
                                                                        value_246 = capture0.get()
                                                                        value_247 = _storage._copy_e18b50ad06c684(value_246, True)
                                                                        value_248 = _Cell(value_247)
                                                                        return value_245(value_248)
                                                                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7), (state, capture0,))
                                                                value_249 = _roots.keep(value_245(value_244))
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_238, value_239, value_240, value_241, value_242, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = _roots.keep(_Vector([value_252], 1))
                                                                local_t2p_l30_f4b3324412_253 = _roots.bind(_Cell(value_253))
                                                            value_255 = _roots.keep(local_t2p_l30_f4b3324412_253)
                                                            value_256 = value_255
                                                        value_257 = _Cell(value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_233, value_235, value_237, value_257)
                                                        _stmt_stack[-1].append(value_258)
                                                        value_259 = value_258
                                                    value_260 = _Cell(value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    value_261 = _roots.keep(_Vector([value_260], 1))
                                                    local_t2p_l31_c45a39a612_261 = _roots.bind(_Cell(value_261))
                                                value_263 = _roots.keep(local_t2p_l31_c45a39a612_261)
                                                value_264 = value_263
                                            return value_264
                                        value_265 = _roots.keep(value_216())
                                        value_266 = _Cell(value_265)
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_211, value_213, value_215, value_266)
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = value_267
                                    raise _Return(value_268)
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_269 = _Cell("Object")
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = _Cell(True)
                                            _stmt_stack[-1].append(value_270)
                                            value_271 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_269, value_270)
                                            _stmt_stack[-1].append(value_271)
                                            local_t2p_l32_adacdc6612_271 = value_271
                                            _roots.scopes[-1].append(local_t2p_l32_adacdc6612_271)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_273 = local_t2p_l32_adacdc6612_271
                                            value_274 = _Cell(value_273)
                                            _stmt_stack[-1].append(value_274)
                                            value_275 = "getPrototypeOf"
                                            value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                                            _stmt_stack[-1].append(value_276)
                                            value_277 = _Cell(value_276)
                                            _stmt_stack[-1].append(value_277)
                                            value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_274, value_277)
                                            _stmt_stack[-1].append(value_278)
                                            local_t2p_l33_2273933e52_278 = value_278
                                            _roots.scopes[-1].append(local_t2p_l33_2273933e52_278)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_280 = local_t2p_l32_adacdc6612_271
                                            value_281 = _Cell(value_280)
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = local_t2p_l33_2273933e52_278
                                            value_283 = _Cell(value_282)
                                            _stmt_stack[-1].append(value_283)
                                            value_284 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_281, value_283)
                                            _stmt_stack[-1].append(value_284)
                                            local_t2p_l34_ff37ecc8ca_284 = value_284
                                            _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_284)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_286 = local_t2p_l34_ff37ecc8ca_284
                                        value_287 = _Cell(value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = local_t2p_l32_adacdc6612_271
                                        value_289 = _Cell(value_288)
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = local_t2p_l33_2273933e52_278
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        def value_292():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_293 = local_t2p_l4_683efe3e44_3.get()
                                                    value_294 = _Cell(value_293)
                                                    value_295 = _Vector([value_294], 1)
                                                    local_t2p_l35_b2aa569bbd_295 = _roots.bind(_Cell(value_295))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_297 = _roots.keep(local_t2p_l35_b2aa569bbd_295)
                                                value_298 = value_297
                                            return value_298
                                        value_299 = _roots.keep(value_292())
                                        value_300 = _Cell(value_299)
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_287, value_289, value_291, value_300)
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = value_301
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell("Object")
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(True)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_304, value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_307, value_308)
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_303, value_310)
                                    value_312 = not (value_311)
                                    value_313 = value_312
                                    value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_313,))
                                    _stmt_stack[-1].append(value_314)
                                    local_t2p_l36_817f2a98e4_314 = value_314
                                    _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_314)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_316 = local_t2p_l36_817f2a98e4_314
                                value_317 = _Cell(value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_317)
                                if value_318:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_320 = _Cell("Object")
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = _Cell(True)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_320, value_321)
                                            _stmt_stack[-1].append(value_322)
                                            local_t2p_l37_91a9f6584d_322 = value_322
                                            _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_322)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_324 = local_t2p_l37_91a9f6584d_322
                                            value_325 = _Cell(value_324)
                                            _stmt_stack[-1].append(value_325)
                                            value_326 = "getPrototypeOf"
                                            value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                                            _stmt_stack[-1].append(value_327)
                                            value_328 = _Cell(value_327)
                                            _stmt_stack[-1].append(value_328)
                                            value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_325, value_328)
                                            _stmt_stack[-1].append(value_329)
                                            local_t2p_l38_1ba6fabe56_329 = value_329
                                            _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_329)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_331 = local_t2p_l37_91a9f6584d_322
                                            value_332 = _Cell(value_331)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = local_t2p_l38_1ba6fabe56_329
                                            value_334 = _Cell(value_333)
                                            _stmt_stack[-1].append(value_334)
                                            value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_332, value_334)
                                            _stmt_stack[-1].append(value_335)
                                            local_t2p_l39_f5e4bdac94_335 = value_335
                                            _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_335)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_337 = local_t2p_l39_f5e4bdac94_335
                                        value_338 = _Cell(value_337)
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = local_t2p_l37_91a9f6584d_322
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = local_t2p_l38_1ba6fabe56_329
                                        value_342 = _Cell(value_341)
                                        _stmt_stack[-1].append(value_342)
                                        def value_343():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_344 = local_t2p_l4_683efe3e44_3.get()
                                                    value_345 = _Cell(value_344)
                                                    value_346 = _Vector([value_345], 1)
                                                    local_t2p_l40_8779ef86a9_346 = _roots.bind(_Cell(value_346))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_348 = _roots.keep(local_t2p_l40_8779ef86a9_346)
                                                value_349 = value_348
                                            return value_349
                                        value_350 = _roots.keep(value_343())
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_338, value_340, value_342, value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = value_352
                                    value_354 = _Cell(value_353)
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_354, value_356)
                                    value_358 = not (value_357)
                                    value_359 = value_358
                                    value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_359,))
                                    _stmt_stack[-1].append(value_360)
                                    value_319 = value_360
                                else:
                                    value_361 = local_t2p_l36_817f2a98e4_314
                                    value_319 = value_361
                                value_362 = _roots.keep(value_319)
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_363)
                            if value_364:
                                _stmt_stack.append([])
                                try:
                                    value_365 = _Cell("TypeError")
                                    _stmt_stack[-1].append(value_365)
                                    value_366 = _Cell(True)
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_365, value_366)
                                    _stmt_stack[-1].append(value_367)
                                    value_368 = _Cell(value_367)
                                    _stmt_stack[-1].append(value_368)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_369 = "volatile config objects must be plain objects or arrays"
                                            value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_369,))
                                            value_371 = _Cell(value_370)
                                            value_372 = _Vector([value_371], 1)
                                            local_t2p_l41_2e65edf862_372 = _roots.bind(_Cell(value_372))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_374 = _roots.keep(local_t2p_l41_2e65edf862_372)
                                        value_375 = value_374
                                    value_376 = _Cell(value_375)
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_368, value_376)
                                    _stmt_stack[-1].append(value_377)
                                    raise _Thrown("_exception_e18b50ad06c684", value_377, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_378 = _Cell("Object")
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = _Cell(True)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_378, value_379)
                                    _stmt_stack[-1].append(value_380)
                                    local_t2p_l42_cf6373f4d7_380 = value_380
                                    _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_380)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_382 = local_t2p_l42_cf6373f4d7_380
                                    value_383 = _Cell(value_382)
                                    _stmt_stack[-1].append(value_383)
                                    value_384 = "freeze"
                                    value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_384,))
                                    _stmt_stack[-1].append(value_385)
                                    value_386 = _Cell(value_385)
                                    _stmt_stack[-1].append(value_386)
                                    value_387 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_383, value_386)
                                    _stmt_stack[-1].append(value_387)
                                    local_t2p_l43_afdf41e8b9_387 = value_387
                                    _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_387)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_389 = local_t2p_l42_cf6373f4d7_380
                                    value_390 = _Cell(value_389)
                                    _stmt_stack[-1].append(value_390)
                                    value_391 = local_t2p_l43_afdf41e8b9_387
                                    value_392 = _Cell(value_391)
                                    _stmt_stack[-1].append(value_392)
                                    value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_390, value_392)
                                    _stmt_stack[-1].append(value_393)
                                    local_t2p_l44_98e87f3811_393 = value_393
                                    _roots.scopes[-1].append(local_t2p_l44_98e87f3811_393)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_395 = local_t2p_l44_98e87f3811_393
                                value_396 = _Cell(value_395)
                                _stmt_stack[-1].append(value_396)
                                value_397 = local_t2p_l42_cf6373f4d7_380
                                value_398 = _Cell(value_397)
                                _stmt_stack[-1].append(value_398)
                                value_399 = local_t2p_l43_afdf41e8b9_387
                                value_400 = _Cell(value_399)
                                _stmt_stack[-1].append(value_400)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_401():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_402 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_402)
                                                    value_403 = _Cell(True)
                                                    _stmt_stack[-1].append(value_403)
                                                    value_404 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_402, value_403)
                                                    _stmt_stack[-1].append(value_404)
                                                    local_t2p_l45_43479e4ff3_404 = value_404
                                                    _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_404)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_406 = local_t2p_l45_43479e4ff3_404
                                                    value_407 = _Cell(value_406)
                                                    _stmt_stack[-1].append(value_407)
                                                    value_408 = "fromEntries"
                                                    value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_408,))
                                                    _stmt_stack[-1].append(value_409)
                                                    value_410 = _Cell(value_409)
                                                    _stmt_stack[-1].append(value_410)
                                                    value_411 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_407, value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    local_t2p_l46_1d7e83e9bb_411 = value_411
                                                    _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_411)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_413 = local_t2p_l45_43479e4ff3_404
                                                    value_414 = _Cell(value_413)
                                                    _stmt_stack[-1].append(value_414)
                                                    value_415 = local_t2p_l46_1d7e83e9bb_411
                                                    value_416 = _Cell(value_415)
                                                    _stmt_stack[-1].append(value_416)
                                                    value_417 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_414, value_416)
                                                    _stmt_stack[-1].append(value_417)
                                                    local_t2p_l47_e24738c294_417 = value_417
                                                    _roots.scopes[-1].append(local_t2p_l47_e24738c294_417)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_419 = local_t2p_l47_e24738c294_417
                                                value_420 = _Cell(value_419)
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = local_t2p_l45_43479e4ff3_404
                                                value_422 = _Cell(value_421)
                                                _stmt_stack[-1].append(value_422)
                                                value_423 = local_t2p_l46_1d7e83e9bb_411
                                                value_424 = _Cell(value_423)
                                                _stmt_stack[-1].append(value_424)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_425 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_425)
                                                                        value_426 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_426)
                                                                        value_427 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_425, value_426)
                                                                        _stmt_stack[-1].append(value_427)
                                                                        local_t2p_l48_6e13c3f6c3_427 = value_427
                                                                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_427)
                                                                    with _roots.heap.statement_context:
                                                                        value_429 = local_t2p_l48_6e13c3f6c3_427
                                                                        value_430 = _Cell(value_429)
                                                                        _stmt_stack[-1].append(value_430)
                                                                        value_431 = "entries"
                                                                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                                                        _stmt_stack[-1].append(value_432)
                                                                        value_433 = _Cell(value_432)
                                                                        _stmt_stack[-1].append(value_433)
                                                                        value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_430, value_433)
                                                                        _stmt_stack[-1].append(value_434)
                                                                        local_t2p_l49_dfa465f779_434 = value_434
                                                                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_434)
                                                                    with _roots.heap.statement_context:
                                                                        value_436 = local_t2p_l48_6e13c3f6c3_427
                                                                        value_437 = _Cell(value_436)
                                                                        _stmt_stack[-1].append(value_437)
                                                                        value_438 = local_t2p_l49_dfa465f779_434
                                                                        value_439 = _Cell(value_438)
                                                                        _stmt_stack[-1].append(value_439)
                                                                        value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_437, value_439)
                                                                        _stmt_stack[-1].append(value_440)
                                                                        local_t2p_l50_a93244f920_440 = value_440
                                                                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_440)
                                                                    value_442 = local_t2p_l50_a93244f920_440
                                                                    value_443 = _Cell(value_442)
                                                                    _stmt_stack[-1].append(value_443)
                                                                    value_444 = local_t2p_l48_6e13c3f6c3_427
                                                                    value_445 = _Cell(value_444)
                                                                    _stmt_stack[-1].append(value_445)
                                                                    value_446 = local_t2p_l49_dfa465f779_434
                                                                    value_447 = _Cell(value_446)
                                                                    _stmt_stack[-1].append(value_447)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_448 = local_t2p_l4_683efe3e44_3.get()
                                                                            value_449 = _Cell(value_448)
                                                                            value_450 = _Vector([value_449], 1)
                                                                            local_t2p_l51_495981ac44_450 = _roots.bind(_Cell(value_450))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_452 = _roots.keep(local_t2p_l51_495981ac44_450)
                                                                        value_453 = value_452
                                                                    value_454 = _Cell(value_453)
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_443, value_445, value_447, value_454)
                                                                    _stmt_stack[-1].append(value_455)
                                                                    value_456 = value_455
                                                                local_t2p_l52_4223434bf1_456 = value_456
                                                                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_456)
                                                            with _roots.heap.statement_context:
                                                                value_458 = local_t2p_l52_4223434bf1_456
                                                                value_459 = _Cell(value_458)
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = "map"
                                                                value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = _Cell(value_461)
                                                                _stmt_stack[-1].append(value_462)
                                                                value_463 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_459, value_462)
                                                                _stmt_stack[-1].append(value_463)
                                                                local_t2p_l53_5fc9cb59f5_463 = value_463
                                                                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_463)
                                                            with _roots.heap.statement_context:
                                                                value_465 = local_t2p_l52_4223434bf1_456
                                                                value_466 = _Cell(value_465)
                                                                _stmt_stack[-1].append(value_466)
                                                                value_467 = local_t2p_l53_5fc9cb59f5_463
                                                                value_468 = _Cell(value_467)
                                                                _stmt_stack[-1].append(value_468)
                                                                value_469 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_466, value_468)
                                                                _stmt_stack[-1].append(value_469)
                                                                local_t2p_l54_0591951947_469 = value_469
                                                                _roots.scopes[-1].append(local_t2p_l54_0591951947_469)
                                                            value_471 = local_t2p_l54_0591951947_469
                                                            value_472 = _Cell(value_471)
                                                            _stmt_stack[-1].append(value_472)
                                                            value_473 = local_t2p_l52_4223434bf1_456
                                                            value_474 = _Cell(value_473)
                                                            _stmt_stack[-1].append(value_474)
                                                            value_475 = local_t2p_l53_5fc9cb59f5_463
                                                            value_476 = _Cell(value_475)
                                                            _stmt_stack[-1].append(value_476)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_477 = _Cell("")
                                                                    _stmt_stack[-1].append(value_477)
                                                                    value_478 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = _Cell("")
                                                                    _stmt_stack[-1].append(value_479)
                                                                    value_480 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_480)
                                                                    value_481 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_481)
                                                                    value_482 = local_t2p_l8_73d7c64049_23.get()
                                                                    _stmt_stack[-1].append(value_482)
                                                                    value_483 = _Cell(value_482)
                                                                    _stmt_stack[-1].append(value_483)
                                                                    def value_484(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_485 = capture0.get()
                                                                            value_486 = _storage._copy_e18b50ad06c684(value_485, True)
                                                                            value_487 = _Cell(value_486)
                                                                            return value_484(value_487)
                                                                        return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c), (state, capture0,))
                                                                    value_488 = _roots.keep(value_484(value_483))
                                                                    value_489 = _Cell(value_488)
                                                                    _stmt_stack[-1].append(value_489)
                                                                    value_490 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_477, value_478, value_479, value_480, value_481, value_489)
                                                                    _stmt_stack[-1].append(value_490)
                                                                    value_491 = _Cell(value_490)
                                                                    _stmt_stack[-1].append(value_491)
                                                                    value_492 = _roots.keep(_Vector([value_491], 1))
                                                                    local_t2p_l55_88de113ff7_492 = _roots.bind(_Cell(value_492))
                                                                value_494 = _roots.keep(local_t2p_l55_88de113ff7_492)
                                                                value_495 = value_494
                                                            value_496 = _Cell(value_495)
                                                            _stmt_stack[-1].append(value_496)
                                                            value_497 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_472, value_474, value_476, value_496)
                                                            _stmt_stack[-1].append(value_497)
                                                            value_498 = value_497
                                                        value_499 = _Cell(value_498)
                                                        _stmt_stack[-1].append(value_499)
                                                        value_500 = _roots.keep(_Vector([value_499], 1))
                                                        local_t2p_l56_3eec12e389_500 = _roots.bind(_Cell(value_500))
                                                    value_502 = _roots.keep(local_t2p_l56_3eec12e389_500)
                                                    value_503 = value_502
                                                value_504 = _Cell(value_503)
                                                _stmt_stack[-1].append(value_504)
                                                value_505 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_420, value_422, value_424, value_504)
                                                _stmt_stack[-1].append(value_505)
                                                value_506 = value_505
                                            return value_506
                                        value_507 = _roots.keep(value_401())
                                        value_508 = _Cell(value_507)
                                        _stmt_stack[-1].append(value_508)
                                        value_509 = _roots.keep(_Vector([value_508], 1))
                                        local_t2p_l57_b6d032597d_509 = _roots.bind(_Cell(value_509))
                                    value_511 = _roots.keep(local_t2p_l57_b6d032597d_509)
                                    value_512 = value_511
                                value_513 = _Cell(value_512)
                                _stmt_stack[-1].append(value_513)
                                value_514 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_396, value_398, value_400, value_513)
                                _stmt_stack[-1].append(value_514)
                                value_515 = value_514
                            raise _Return(value_515)
                    except _Thrown as value_158:
                        raise
                except BaseException as value_158:
                    value_157 = value_158
                if not isinstance(value_157, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_157):
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_516 = local_t2p_l8_73d7c64049_23.get()
                                        local_t2p_l58_6c79e4146d_516 = value_516
                                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_516)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_518 = local_t2p_l58_6c79e4146d_516
                                        value_519 = _Cell(value_518)
                                        _stmt_stack[-1].append(value_519)
                                        value_520 = "delete"
                                        value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_520,))
                                        _stmt_stack[-1].append(value_521)
                                        value_522 = _Cell(value_521)
                                        _stmt_stack[-1].append(value_522)
                                        value_523 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_519, value_522)
                                        _stmt_stack[-1].append(value_523)
                                        local_t2p_l59_1390630493_523 = value_523
                                        _roots.scopes[-1].append(local_t2p_l59_1390630493_523)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_525 = local_t2p_l58_6c79e4146d_516
                                        value_526 = _Cell(value_525)
                                        _stmt_stack[-1].append(value_526)
                                        value_527 = local_t2p_l59_1390630493_523
                                        value_528 = _Cell(value_527)
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_526, value_528)
                                        _stmt_stack[-1].append(value_529)
                                        local_t2p_l60_9f8a8b22eb_529 = value_529
                                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_529)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_531 = local_t2p_l60_9f8a8b22eb_529
                                    value_532 = _Cell(value_531)
                                    _stmt_stack[-1].append(value_532)
                                    value_533 = local_t2p_l58_6c79e4146d_516
                                    value_534 = _Cell(value_533)
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = local_t2p_l59_1390630493_523
                                    value_536 = _Cell(value_535)
                                    _stmt_stack[-1].append(value_536)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_537 = local_t2p_l4_683efe3e44_3.get()
                                            value_538 = _Cell(value_537)
                                            value_539 = _Vector([value_538], 1)
                                            local_t2p_l61_2f58a2b6a6_539 = _roots.bind(_Cell(value_539))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_541 = _roots.keep(local_t2p_l61_2f58a2b6a6_539)
                                        value_542 = value_541
                                    value_543 = _Cell(value_542)
                                    _stmt_stack[-1].append(value_543)
                                    value_544 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_532, value_534, value_536, value_543)
                                    _stmt_stack[-1].append(value_544)
                                    value_545 = value_544
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_158:
                        value_157 = value_158
                if value_157 is not None:
                    raise value_157
            _stmt_stack.append([])
            try:
                value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_546)
                raise _Return(value_546)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d = False
def fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d = True
    with state._heap.frame(state, (local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("current")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l66_5e235f308e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l66_5e235f308e_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("vendor_cosmokit_src_volatile_ts:662")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("snapshot")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(1.0)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_17()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_11, value_12, value_13, value_14, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = local_t2p_l65_f9c133897b_3.get()
                        value_25 = _Cell(value_24)
                        value_26 = _Vector([value_25], 1)
                        local_t2p_l67_c324e1f797_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l67_c324e1f797_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("snapshot")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_21, value_23, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_36 = _Cell("Object")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(True)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l68_7c1e8a52bd_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l68_7c1e8a52bd_38
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = "freeze"
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l69_b7c6e616fa_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l68_7c1e8a52bd_38
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l69_b7c6e616fa_45
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l70_df915044d4_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l70_df915044d4_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l68_7c1e8a52bd_38
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l69_b7c6e616fa_45
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_59)
                                    local_t2p_l71_410ee583b3_59 = value_59
                                    _roots.scopes[-1].append(local_t2p_l71_410ee583b3_59)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l71_410ee583b3_59
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell("get")
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("get")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(False)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(True)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l66_5e235f308e_7
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    def value_71(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_72 = capture0.get()
                                            value_73 = _Cell(value_72)
                                            return value_71(value_73)
                                        return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62), (state, capture0,))
                                    value_74 = _roots.keep(value_71(value_70))
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_64, value_65, value_66, value_67, value_68, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l71_410ee583b3_59
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("write")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_82, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell("")
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l66_5e235f308e_7
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    def value_95(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_96 = capture0.get()
                                            value_97 = _Cell(value_96)
                                            return value_95(value_97)
                                        return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a), (state, capture0,))
                                    value_98 = _roots.keep(value_95(value_94))
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_88, value_89, value_90, value_91, value_92, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("value")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineComputedMethod_12_564808f3e0(state, value_80, value_87, value_101, value_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_104 = local_t2p_l71_410ee583b3_59
                                value_105 = value_104
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _roots.keep(_Vector([value_106], 1))
                            local_t2p_l72_8a8b358134_107 = _roots.bind(_Cell(value_107))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_109 = _roots.keep(local_t2p_l72_8a8b358134_107)
                        value_110 = value_109
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_111)
                    _stmt_stack[-1].append(value_112)
                    value_113 = value_112
                _roots.operands[0].append(value_113)
                return value_113
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_114)
                return value_114
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768 = False
def fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768 = True
    with state._heap.frame(state, (local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l76_7abea40ec6_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                        value_8 = value_7
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "object"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l77_93acd82ba8_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_18 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_18:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l77_93acd82ba8_16.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                                    if value_21:
                                        def value_22():
                                            with _roots.heap.statement_context:
                                                value_23 = local_t2p_l76_7abea40ec6_3.get()
                                                _stmt_stack[-1].append(value_23)
                                                value_24 = _Cell(value_23)
                                                _stmt_stack[-1].append(value_24)
                                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_25)
                                                value_26 = _Cell(value_25)
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_24, value_26)
                                                value_28 = not (value_27)
                                                value_29 = value_28
                                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                                                _stmt_stack[-1].append(value_30)
                                                local_t2p_l77_93acd82ba8_16.value = value_30
                                        value_22()
                                    else:
                                        def value_31():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_31()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l77_93acd82ba8_16.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                                    if value_34:
                                        def value_35():
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l76_7abea40ec6_3.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _Cell(value_38)
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell("write")
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_37, value_42)
                                                value_44 = value_43
                                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                                                _stmt_stack[-1].append(value_45)
                                                local_t2p_l77_93acd82ba8_16.value = value_45
                                        value_35()
                                    else:
                                        def value_46():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_46()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l77_93acd82ba8_16.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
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
            try:
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26 = False
def fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("visit")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l82_620cd159b2_7 = value_7
                _roots.scopes[-1].append(local_t2p_l82_620cd159b2_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l82_620cd159b2_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_14 = _Cell("ancestors")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l83_8862fa430a_16 = value_16
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l82_620cd159b2_7
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("visit")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(2.0)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l83_8862fa430a_16
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l82_620cd159b2_7
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_20, value_21, value_22, value_23, value_24, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l83_8862fa430a_16
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("Set")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                with _roots.heap.scope_context:
                    try:
                        value_45 = _Vector([], 0)
                        local_t2p_l84_b80febd6a6_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l84_b80febd6a6_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_44, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l82_620cd159b2_7
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l81_ac80d6242e_3.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = _Vector([], 0)
                                local_t2p_l85_d19e62c43f_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l85_d19e62c43f_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _roots.keep(_Vector([value_60, value_67], 2))
                        local_t2p_l86_e42fdd540d_68 = _roots.bind(_Cell(value_68))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l86_e42fdd540d_68)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("visit")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_56, value_58, value_72, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_76)
                return value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb = False
def fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3, local_t2p_l91_73f9084c56_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb = True
    with state._heap.frame(state, (local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3, local_t2p_l91_73f9084c56_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l90_7eadb0def4_3.get()
                        local_t2p_l92_887e886a3b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l92_887e886a3b_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("write")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l93_bae8f70828_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l92_887e886a3b_6
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l93_bae8f70828_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l94_457d2acd90_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l94_457d2acd90_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l92_887e886a3b_6
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l93_bae8f70828_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l91_73f9084c56_4.get()
                                    local_t2p_l95_83189293b8_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l95_83189293b8_29)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l95_83189293b8_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "get"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l96_15cb31a92e_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l95_83189293b8_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l96_15cb31a92e_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l97_710aa6b62f_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l97_710aa6b62f_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l95_83189293b8_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l96_15cb31a92e_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l98_fb80d8a83a_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_52 = _roots.keep(local_t2p_l98_fb80d8a83a_50)
                                    value_53 = value_52
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l99_92f082e013_58 = _roots.bind(_Cell(value_58))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l99_92f082e013_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_65)
                return value_65
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l100_b145b592de_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l100_b145b592de_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "for"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l101_11840e347f_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l100_b145b592de_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l101_11840e347f_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l102_cfdbf1cea5_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l102_cfdbf1cea5_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l100_b145b592de_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l101_11840e347f_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = "cosmokit.volatile.write"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l103_c6600a5705_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l103_c6600a5705_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l104_7e36effbcb_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l104_7e36effbcb_1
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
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
                value_4 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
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
                value_7 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("createVolatile")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("createVolatile_1743")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isVolatile")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("isVolatile_2149")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02(state)
                    def clone():
                        return value_14()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("volatileEntries")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("volatileEntries_2585")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c(state)
                    def clone():
                        return value_23()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("updateVolatile")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("updateVolatile_3505")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028(state)
                    def clone():
                        return value_32()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _roots.keep(_Vector([value_9, value_18, value_27, value_36], 4))
                local_t2p_l105_94afa48e74_37 = _roots.bind(_Cell(value_37))
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l105_94afa48e74_37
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

def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l106_ce297db04e_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l106_ce297db04e_1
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94 = True
    with state._heap.frame(state, (local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l108_d9cd7b3475_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l110_ea352cdc7a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l110_ea352cdc7a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l110_ea352cdc7a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47 = True
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("vendor_cosmokit_src_volatile_ts:662")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("snapshot")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l115_7d3eede67d_4.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l111_90fcc95819_0.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l116_1b5eaeac14_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l116_1b5eaeac14_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("snapshot")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_27, value_28, value_29)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, local_t2p_l121_e79894b9e9_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, local_t2p_l121_e79894b9e9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l121_e79894b9e9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l118_0f6ac37989_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l119_ee62bc8e3f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l121_e79894b9e9_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, local_t2p_l126_a538c967b7_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, local_t2p_l126_a538c967b7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l126_a538c967b7_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l127_ca7e0756c7_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l128_3a025aedb1_9 = _roots.bind(_Cell(None, False))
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
                                    value_13 = local_t2p_l127_ca7e0756c7_8.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_14, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l128_3a025aedb1_9.value = value_16
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l129_56603719a4_16 = _roots.bind(_Cell(value_12.value))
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
                                                                        value_23 = local_t2p_l127_ca7e0756c7_8.get()
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = _Cell(value_23)
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_24)
                                                                except _Thrown as value_22:
                                                                    if value_22.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l130_57da4bd172_25 = _roots.bind(_Cell(value_22.value))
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
                                                            local_t2p_l131_8161343142_26 = _roots.bind(_Cell(value_19.value))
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
                                            value_28 = local_t2p_l129_56603719a4_16.get()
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
                    value_29 = local_t2p_l128_3a025aedb1_9.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
                local_t2p_l132_5f21fb8a24_30 = value_30
                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_30)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l133_93c8fd8dd5_31 = _roots.bind(_Cell(None, False))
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
                                    value_35 = local_t2p_l127_ca7e0756c7_8.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l133_93c8fd8dd5_31.value = value_38
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l134_a802cd0be7_38 = _roots.bind(_Cell(value_34.value))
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
                                                                        value_45 = local_t2p_l127_ca7e0756c7_8.get()
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = _Cell(value_45)
                                                                        _stmt_stack[-1].append(value_46)
                                                                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_46)
                                                                except _Thrown as value_44:
                                                                    if value_44.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l135_096085a258_47 = _roots.bind(_Cell(value_44.value))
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
                                                            local_t2p_l136_ae846fa7aa_48 = _roots.bind(_Cell(value_41.value))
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
                                            value_50 = local_t2p_l134_a802cd0be7_38.get()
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
                    value_51 = local_t2p_l133_93c8fd8dd5_31.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                local_t2p_l137_81d478ef98_52 = value_52
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_52)
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l127_ca7e0756c7_8.get()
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l132_5f21fb8a24_30
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("vendor_cosmokit_src_volatile_ts:662")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(1.0)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("")
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(True)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(True)
                        _stmt_stack[-1].append(value_65)
                        def value_66():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_66()
                            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94), (state, ))
                        value_67 = _roots.keep(value_66())
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_60, value_61, value_62, value_63, value_64, value_65, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        with _roots.heap.scope_context:
                            try:
                                value_73 = local_t2p_l137_81d478ef98_52
                                value_74 = _Cell(value_73)
                                value_75 = local_t2p_l122_6062ad4e09_0.get()
                                value_76 = _Cell(value_75)
                                value_77 = _Vector([value_74, value_76], 2)
                                local_t2p_l138_ca7e7b6362_77 = _roots.bind(_Cell(value_77))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_79 = _roots.keep(local_t2p_l138_ca7e7b6362_77)
                            value_80 = value_79
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(True)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_70, value_72, value_81, value_82, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _roots.keep(_Vector([value_59, value_85], 2))
                        local_t2p_l139_5521bc3a57_86 = _roots.bind(_Cell(value_86))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = _roots.keep(local_t2p_l139_5521bc3a57_86)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_90)
                _stmt_stack[-1].append(value_91)
                raise _Return(value_91)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l144_afba9a0f90_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l141_870182163f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l142_7614050236_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l144_afba9a0f90_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a, unit_a28d0c353178
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a = True
    with state._heap.frame(state, (local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

def fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62"
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l149_a3697c3e83_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l153_32630c5be0_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l150_e87f8ce08f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l151_9fc4f6207a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, local_t2p_l158_d72a5b5a82_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd = True
    with state._heap.frame(state, (local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, local_t2p_l158_d72a5b5a82_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l158_d72a5b5a82_4.get()
                            local_t2p_l159_6525af1b89_6 = value_6
                            _roots.scopes[-1].append(local_t2p_l159_6525af1b89_6)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l154_d6377fcd0c_0.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = local_t2p_l159_6525af1b89_6
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_13 = local_t2p_l159_6525af1b89_6
                        value_14 = value_13
                    value_15 = _roots.keep(value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_16)
                return value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a = True
    with state._heap.frame(state, (local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l160_dba3228c45_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l164_eedf7b2887_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l161_56399994a4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l162_8080691cd2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l164_eedf7b2887_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b = True
    with state._heap.frame(state, (local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l166_17780fbaaa_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l168_b0cb593167_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l165_e9f40e69ab_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l168_b0cb593167_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9 = True
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l174_40543aba3e_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l175_9a4619eb6b_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l176_e12fe5541c_10 = _roots.bind(_Cell(None, False))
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
                                    value_14 = local_t2p_l175_9a4619eb6b_9.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l176_e12fe5541c_10.value = value_17
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l177_6943ff4e80_17 = _roots.bind(_Cell(value_13.value))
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
                                                                        value_24 = local_t2p_l175_9a4619eb6b_9.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _Cell(value_24)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_25)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l178_3fae759af4_26 = _roots.bind(_Cell(value_23.value))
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
                                                    if value_20.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l179_3f91bb9e57_27 = _roots.bind(_Cell(value_20.value))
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
                                            value_29 = local_t2p_l177_6943ff4e80_17.get()
                                            _stmt_stack[-1].append(value_29)
                                            raise _Thrown("_exception_e18b50ad06c684", value_29, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                    value_30 = local_t2p_l176_e12fe5541c_10.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                local_t2p_l180_1b5db7117d_31 = value_31
                _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_31)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l181_d33c509333_32 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_34 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l175_9a4619eb6b_9.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l181_d33c509333_32.value = value_39
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_35:
                                if value_35.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l182_cadb927072_39 = _roots.bind(_Cell(value_35.value))
                                        with _roots.heap.statement_context:
                                            value_41 = None
                                            try:
                                                try:
                                                    def value_43():
                                                        with _roots.heap.statement_context:
                                                            value_44 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_46 = local_t2p_l175_9a4619eb6b_9.get()
                                                                        _stmt_stack[-1].append(value_46)
                                                                        value_47 = _Cell(value_46)
                                                                        _stmt_stack[-1].append(value_47)
                                                                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_47)
                                                                except _Thrown as value_45:
                                                                    if value_45.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l183_c8ce4b4dfb_48 = _roots.bind(_Cell(value_45.value))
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
                                                    value_43()
                                                except _Thrown as value_42:
                                                    if value_42.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l184_b59a86a168_49 = _roots.bind(_Cell(value_42.value))
                                                    else:
                                                        raise
                                            except BaseException as value_42:
                                                value_41 = value_42
                                            if not isinstance(value_41, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_41):
                                                        pass
                                                except BaseException as value_42:
                                                    value_41 = value_42
                                            if value_41 is not None:
                                                raise value_41
                                        _stmt_stack.append([])
                                        try:
                                            value_51 = local_t2p_l182_cadb927072_39.get()
                                            _stmt_stack[-1].append(value_51)
                                            raise _Thrown("_exception_e18b50ad06c684", value_51, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_35:
                            value_34 = value_35
                        if not isinstance(value_34, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_34):
                                    pass
                            except BaseException as value_35:
                                value_34 = value_35
                        if value_34 is not None:
                            raise value_34
                    value_52 = local_t2p_l181_d33c509333_32.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                local_t2p_l185_cf50a3ed13_53 = value_53
                _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_53)
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l175_9a4619eb6b_9.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(2.0)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_56, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l169_cfb1510321_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l185_cf50a3ed13_53
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        with _roots.heap.scope_context:
                            try:
                                value_67 = _Vector([], 0)
                                local_t2p_l186_9ff616a9ae_67 = _roots.bind(_Cell(value_67))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_69 = _roots.keep(local_t2p_l186_9ff616a9ae_67)
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l170_ee05324780_1.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_70, value_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l186_9ff616a9ae_67.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l180_1b5db7117d_31
                                value_76 = value_74.capacity
                                try:
                                    value_74.cells.append(_Cell(value_75))
                                    value_77 = len(value_74.cells)
                                    value_74.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
                                    if value_74.capacity != value_76:
                                        value_74.owner = object()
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
                            value_78 = _roots.keep(local_t2p_l186_9ff616a9ae_67)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _roots.keep(_Vector([value_66, value_82], 2))
                        local_t2p_l187_a8ac76b31e_83 = _roots.bind(_Cell(value_83))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = _roots.keep(local_t2p_l187_a8ac76b31e_83)
                    value_86 = value_85
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("visit")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(True)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_62, value_64, value_87, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                raise _Return(value_90)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, local_t2p_l193_447a231ebb_5):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f = True
    with state._heap.frame(state, (local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, local_t2p_l193_447a231ebb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l189_8a5c294126_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l193_447a231ebb_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l190_f685e4f0ec_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l191_cb775d94fb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l193_447a231ebb_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa = True
    with state._heap.frame(state, (local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("vendor_cosmokit_src_volatile_ts:2149")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isVolatile")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_9, value_10, value_11, value_12, value_13, value_14, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l200_41909c15b8_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l202_29620d5fd4_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l202_29620d5fd4_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("isVolatile")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_19, value_21, value_28, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                if value_33:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_34)
                                        local_t2p_l203_4e0e49947a_34 = value_34
                                        _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_34)
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l203_4e0e49947a_34
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell("path")
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = local_t2p_l201_6cec617665_7.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_37, value_38, value_40)
                                    with _roots.heap.statement_context:
                                        value_42 = local_t2p_l203_4e0e49947a_34
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell("ref")
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l200_41909c15b8_6.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_43, value_44, value_46)
                                    value_48 = local_t2p_l203_4e0e49947a_34
                                    value_49 = value_48
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _roots.keep(_Vector([value_50], 1))
                                local_t2p_l204_5d2babe075_51 = _roots.bind(_Cell(value_51))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l204_5d2babe075_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_55)
                        _stmt_stack[-1].append(value_56)
                        raise _Return(value_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_57 = local_t2p_l200_41909c15b8_6.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                        value_60 = not (value_59)
                        value_61 = value_60
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l205_1523613f66_62 = _roots.bind(_Cell(value_62))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_64 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_64:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l205_1523613f66_62.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                                    value_68 = not (value_67)
                                    if value_68:
                                        def value_69():
                                            _stmt_stack.append([])
                                            try:
                                                value_70 = local_t2p_l200_41909c15b8_6.get()
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_71)
                                                value_73 = value_72
                                                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = "object"
                                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_75, value_78)
                                                value_80 = not (value_79)
                                                value_81 = value_80
                                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                                                _stmt_stack[-1].append(value_82)
                                                local_t2p_l205_1523613f66_62.value = value_82
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_69()
                                    else:
                                        def value_83():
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
                                        value_83()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_84 = local_t2p_l205_1523613f66_62.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                                    value_87 = not (value_86)
                                    if value_87:
                                        def value_88():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_89 = local_t2p_l194_cfeac37c04_0.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        local_t2p_l206_5d7f623191_91 = value_91
                                                        _roots.scopes[-1].append(local_t2p_l206_5d7f623191_91)
                                                    with _roots.heap.statement_context:
                                                        value_93 = local_t2p_l206_5d7f623191_91
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = "has"
                                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_94, value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        local_t2p_l207_f203ca8f52_98 = value_98
                                                        _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_98)
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l206_5d7f623191_91
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = local_t2p_l207_f203ca8f52_98
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_101, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l208_22c452a454_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l208_22c452a454_104)
                                                    value_106 = local_t2p_l208_22c452a454_104
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l206_5d7f623191_91
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l207_f203ca8f52_98
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_112 = local_t2p_l200_41909c15b8_6.get()
                                                            value_113 = _Cell(value_112)
                                                            value_114 = _Vector([value_113], 1)
                                                            local_t2p_l209_724b6680cc_114 = _roots.bind(_Cell(value_114))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_116 = _roots.keep(local_t2p_l209_724b6680cc_114)
                                                        value_117 = value_116
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_107, value_109, value_111, value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = value_119
                                                local_t2p_l205_1523613f66_62.value = value_120
                                        value_88()
                                    else:
                                        def value_121():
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
                                        value_121()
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
                    value_122 = local_t2p_l205_1523613f66_62.get()
                    _stmt_stack[-1].append(value_122)
                    value_123 = value_122
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                if value_125:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_126 = _Vector([], 0)
                                local_t2p_l210_0f00f135c2_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l210_0f00f135c2_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_130)
                        _stmt_stack[-1].append(value_131)
                        raise _Return(value_131)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_132 = _Cell("Array")
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell(True)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_132, value_133)
                                _stmt_stack[-1].append(value_134)
                                local_t2p_l211_804722c2e7_134 = value_134
                                _roots.scopes[-1].append(local_t2p_l211_804722c2e7_134)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_136 = local_t2p_l211_804722c2e7_134
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = "isArray"
                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_137, value_140)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l212_c44a312e45_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l212_c44a312e45_141)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l211_804722c2e7_134
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l212_c44a312e45_141
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_144, value_146)
                                _stmt_stack[-1].append(value_147)
                                local_t2p_l213_82c75efeee_147 = value_147
                                _roots.scopes[-1].append(local_t2p_l213_82c75efeee_147)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_149 = local_t2p_l213_82c75efeee_147
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = local_t2p_l211_804722c2e7_134
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = local_t2p_l212_c44a312e45_141
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            with _roots.heap.scope_context:
                                try:
                                    value_155 = local_t2p_l200_41909c15b8_6.get()
                                    value_156 = _Cell(value_155)
                                    value_157 = _Vector([value_156], 1)
                                    local_t2p_l214_0cab2ba1c0_157 = _roots.bind(_Cell(value_157))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_159 = _roots.keep(local_t2p_l214_0cab2ba1c0_157)
                                value_160 = value_159
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_150, value_152, value_154, value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = value_162
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_164)
                        value_166 = not (value_165)
                        value_167 = value_166
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                        _stmt_stack[-1].append(value_168)
                        local_t2p_l215_d22d0faa12_168 = _roots.bind(_Cell(value_168))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_170 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_170:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_171 = local_t2p_l215_d22d0faa12_168.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                                    if value_173:
                                        def value_174():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_175 = _Cell("Object")
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = _Cell(True)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_175, value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        local_t2p_l216_8c17a7d239_177 = value_177
                                                        _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_177)
                                                    with _roots.heap.statement_context:
                                                        value_179 = local_t2p_l216_8c17a7d239_177
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = "getPrototypeOf"
                                                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_180, value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        local_t2p_l217_b4ca42f6f8_184 = value_184
                                                        _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_184)
                                                    with _roots.heap.statement_context:
                                                        value_186 = local_t2p_l216_8c17a7d239_177
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = local_t2p_l217_b4ca42f6f8_184
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_187, value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        local_t2p_l218_d0778f7314_190 = value_190
                                                        _roots.scopes[-1].append(local_t2p_l218_d0778f7314_190)
                                                    value_192 = local_t2p_l218_d0778f7314_190
                                                    value_193 = _Cell(value_192)
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = local_t2p_l216_8c17a7d239_177
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = local_t2p_l217_b4ca42f6f8_184
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_198 = local_t2p_l200_41909c15b8_6.get()
                                                            value_199 = _Cell(value_198)
                                                            value_200 = _Vector([value_199], 1)
                                                            local_t2p_l219_02df5149c4_200 = _roots.bind(_Cell(value_200))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_202 = _roots.keep(local_t2p_l219_02df5149c4_200)
                                                        value_203 = value_202
                                                    value_204 = _Cell(value_203)
                                                    _stmt_stack[-1].append(value_204)
                                                    value_205 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_193, value_195, value_197, value_204)
                                                    _stmt_stack[-1].append(value_205)
                                                    value_206 = value_205
                                                value_207 = _Cell(value_206)
                                                _stmt_stack[-1].append(value_207)
                                                value_208 = _Cell("Object")
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = _Cell(True)
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_208, value_209)
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = _Cell(value_210)
                                                _stmt_stack[-1].append(value_211)
                                                value_212 = _Cell("prototype")
                                                _stmt_stack[-1].append(value_212)
                                                value_213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_211, value_212)
                                                _stmt_stack[-1].append(value_213)
                                                value_214 = _Cell(value_213)
                                                _stmt_stack[-1].append(value_214)
                                                value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_207, value_214)
                                                value_216 = not (value_215)
                                                value_217 = value_216
                                                value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_217,))
                                                _stmt_stack[-1].append(value_218)
                                                local_t2p_l215_d22d0faa12_168.value = value_218
                                        value_174()
                                    else:
                                        def value_219():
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
                                        value_219()
                                with _roots.heap.statement_context:
                                    value_220 = local_t2p_l215_d22d0faa12_168.get()
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                                    if value_222:
                                        def value_223():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_224 = _Cell("Object")
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = _Cell(True)
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_224, value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        local_t2p_l220_e44eb8cb0e_226 = value_226
                                                        _roots.scopes[-1].append(local_t2p_l220_e44eb8cb0e_226)
                                                    with _roots.heap.statement_context:
                                                        value_228 = local_t2p_l220_e44eb8cb0e_226
                                                        value_229 = _Cell(value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = "getPrototypeOf"
                                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_229, value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        local_t2p_l221_d6c300ab65_233 = value_233
                                                        _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_233)
                                                    with _roots.heap.statement_context:
                                                        value_235 = local_t2p_l220_e44eb8cb0e_226
                                                        value_236 = _Cell(value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = local_t2p_l221_d6c300ab65_233
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_236, value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        local_t2p_l222_6f0d581dde_239 = value_239
                                                        _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_239)
                                                    value_241 = local_t2p_l222_6f0d581dde_239
                                                    value_242 = _Cell(value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = local_t2p_l220_e44eb8cb0e_226
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l221_d6c300ab65_233
                                                    value_246 = _Cell(value_245)
                                                    _stmt_stack[-1].append(value_246)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_247 = local_t2p_l200_41909c15b8_6.get()
                                                            value_248 = _Cell(value_247)
                                                            value_249 = _Vector([value_248], 1)
                                                            local_t2p_l223_5ab93ccfa9_249 = _roots.bind(_Cell(value_249))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_251 = _roots.keep(local_t2p_l223_5ab93ccfa9_249)
                                                        value_252 = value_251
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_242, value_244, value_246, value_253)
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = value_254
                                                value_256 = _Cell(value_255)
                                                _stmt_stack[-1].append(value_256)
                                                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_257)
                                                value_258 = _Cell(value_257)
                                                _stmt_stack[-1].append(value_258)
                                                value_259 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_256, value_258)
                                                value_260 = not (value_259)
                                                value_261 = value_260
                                                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_261,))
                                                _stmt_stack[-1].append(value_262)
                                                local_t2p_l215_d22d0faa12_168.value = value_262
                                        value_223()
                                    else:
                                        def value_263():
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
                                        value_263()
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
                    value_264 = local_t2p_l215_d22d0faa12_168.get()
                    _stmt_stack[-1].append(value_264)
                    value_265 = value_264
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_266)
                if value_267:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_268 = _Vector([], 0)
                                local_t2p_l224_cf6aece5de_268 = _roots.bind(_Cell(value_268))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_270 = _roots.keep(local_t2p_l224_cf6aece5de_268)
                            value_271 = value_270
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_272)
                        _stmt_stack[-1].append(value_273)
                        raise _Return(value_273)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_274 = local_t2p_l194_cfeac37c04_0.get()
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275)
                        _stmt_stack[-1].append(value_276)
                        local_t2p_l225_a8efe57cb0_276 = value_276
                        _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_276)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_278 = local_t2p_l225_a8efe57cb0_276
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = "add"
                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_279, value_282)
                        _stmt_stack[-1].append(value_283)
                        local_t2p_l226_6c9e9c148d_283 = value_283
                        _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_283)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_285 = local_t2p_l225_a8efe57cb0_276
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = local_t2p_l226_6c9e9c148d_283
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_286, value_288)
                        _stmt_stack[-1].append(value_289)
                        local_t2p_l227_2d4d13c241_289 = value_289
                        _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_291 = local_t2p_l227_2d4d13c241_289
                    value_292 = _Cell(value_291)
                    _stmt_stack[-1].append(value_292)
                    value_293 = local_t2p_l225_a8efe57cb0_276
                    value_294 = _Cell(value_293)
                    _stmt_stack[-1].append(value_294)
                    value_295 = local_t2p_l226_6c9e9c148d_283
                    value_296 = _Cell(value_295)
                    _stmt_stack[-1].append(value_296)
                    with _roots.heap.scope_context:
                        try:
                            value_297 = local_t2p_l200_41909c15b8_6.get()
                            value_298 = _Cell(value_297)
                            value_299 = _Vector([value_298], 1)
                            local_t2p_l228_6a7fb1bc94_299 = _roots.bind(_Cell(value_299))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_301 = _roots.keep(local_t2p_l228_6a7fb1bc94_299)
                        value_302 = value_301
                    value_303 = _Cell(value_302)
                    _stmt_stack[-1].append(value_303)
                    value_304 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_292, value_294, value_296, value_303)
                    _stmt_stack[-1].append(value_304)
                    value_305 = value_304
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_306 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_308 = _Cell("Object")
                                            _stmt_stack[-1].append(value_308)
                                            value_309 = _Cell(True)
                                            _stmt_stack[-1].append(value_309)
                                            value_310 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_308, value_309)
                                            _stmt_stack[-1].append(value_310)
                                            local_t2p_l229_5aaa784563_310 = value_310
                                            _roots.scopes[-1].append(local_t2p_l229_5aaa784563_310)
                                        with _roots.heap.statement_context:
                                            value_312 = local_t2p_l229_5aaa784563_310
                                            value_313 = _Cell(value_312)
                                            _stmt_stack[-1].append(value_313)
                                            value_314 = "entries"
                                            value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_314,))
                                            _stmt_stack[-1].append(value_315)
                                            value_316 = _Cell(value_315)
                                            _stmt_stack[-1].append(value_316)
                                            value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_313, value_316)
                                            _stmt_stack[-1].append(value_317)
                                            local_t2p_l230_8e22a7c75d_317 = value_317
                                            _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_317)
                                        with _roots.heap.statement_context:
                                            value_319 = local_t2p_l229_5aaa784563_310
                                            value_320 = _Cell(value_319)
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = local_t2p_l230_8e22a7c75d_317
                                            value_322 = _Cell(value_321)
                                            _stmt_stack[-1].append(value_322)
                                            value_323 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_320, value_322)
                                            _stmt_stack[-1].append(value_323)
                                            local_t2p_l231_a364d5672e_323 = value_323
                                            _roots.scopes[-1].append(local_t2p_l231_a364d5672e_323)
                                        value_325 = local_t2p_l231_a364d5672e_323
                                        value_326 = _Cell(value_325)
                                        _stmt_stack[-1].append(value_326)
                                        value_327 = local_t2p_l229_5aaa784563_310
                                        value_328 = _Cell(value_327)
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = local_t2p_l230_8e22a7c75d_317
                                        value_330 = _Cell(value_329)
                                        _stmt_stack[-1].append(value_330)
                                        def value_331():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_332 = local_t2p_l200_41909c15b8_6.get()
                                                    value_333 = _Cell(value_332)
                                                    value_334 = _Vector([value_333], 1)
                                                    local_t2p_l232_30d45adcf1_334 = _roots.bind(_Cell(value_334))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_336 = _roots.keep(local_t2p_l232_30d45adcf1_334)
                                                value_337 = value_336
                                            return value_337
                                        value_338 = _roots.keep(value_331())
                                        value_339 = _Cell(value_338)
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_326, value_328, value_330, value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = value_340
                                    local_t2p_l233_e0ea624ee3_341 = value_341
                                    _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_341)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_343 = local_t2p_l233_e0ea624ee3_341
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = "flatMap"
                                    value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_344, value_347)
                                    _stmt_stack[-1].append(value_348)
                                    local_t2p_l234_99f8724dff_348 = value_348
                                    _roots.scopes[-1].append(local_t2p_l234_99f8724dff_348)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_350 = local_t2p_l233_e0ea624ee3_341
                                    value_351 = _Cell(value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = local_t2p_l234_99f8724dff_348
                                    value_353 = _Cell(value_352)
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_351, value_353)
                                    _stmt_stack[-1].append(value_354)
                                    local_t2p_l235_26c22d455c_354 = value_354
                                    _roots.scopes[-1].append(local_t2p_l235_26c22d455c_354)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_356 = local_t2p_l235_26c22d455c_354
                                value_357 = _Cell(value_356)
                                _stmt_stack[-1].append(value_357)
                                value_358 = local_t2p_l233_e0ea624ee3_341
                                value_359 = _Cell(value_358)
                                _stmt_stack[-1].append(value_359)
                                value_360 = local_t2p_l234_99f8724dff_348
                                value_361 = _Cell(value_360)
                                _stmt_stack[-1].append(value_361)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_362 = _Cell("")
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = _Cell("")
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = _Cell(False)
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = _Cell(True)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = local_t2p_l195_c327a541d6_1.get()
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = _Cell(value_367)
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = local_t2p_l201_6cec617665_7.get()
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = _Cell(value_369)
                                        _stmt_stack[-1].append(value_370)
                                        def value_371(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_372 = capture0.get()
                                                value_373 = _Cell(value_372)
                                                value_374 = capture1.get()
                                                value_375 = _storage._copy_e18b50ad06c684(value_374, True)
                                                value_376 = _Cell(value_375)
                                                return value_371(value_373, value_376)
                                            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f), (state, capture0, capture1,))
                                        value_377 = _roots.keep(value_371(value_368, value_370))
                                        value_378 = _Cell(value_377)
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_362, value_363, value_364, value_365, value_366, value_378)
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = _Cell(value_379)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = _roots.keep(_Vector([value_380], 1))
                                        local_t2p_l236_fe30b3e5b5_381 = _roots.bind(_Cell(value_381))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_383 = _roots.keep(local_t2p_l236_fe30b3e5b5_381)
                                    value_384 = value_383
                                value_385 = _Cell(value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_357, value_359, value_361, value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = value_386
                            raise _Return(value_387)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_307:
                        raise
                except BaseException as value_307:
                    value_306 = value_307
                if not isinstance(value_306, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_306):
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_388 = local_t2p_l194_cfeac37c04_0.get()
                                        _stmt_stack[-1].append(value_388)
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389)
                                        _stmt_stack[-1].append(value_390)
                                        local_t2p_l237_c486ecb3d7_390 = value_390
                                        _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_390)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_392 = local_t2p_l237_c486ecb3d7_390
                                        value_393 = _Cell(value_392)
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = "delete"
                                        value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                                        _stmt_stack[-1].append(value_395)
                                        value_396 = _Cell(value_395)
                                        _stmt_stack[-1].append(value_396)
                                        value_397 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_393, value_396)
                                        _stmt_stack[-1].append(value_397)
                                        local_t2p_l238_82cc8a8f4f_397 = value_397
                                        _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_397)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_399 = local_t2p_l237_c486ecb3d7_390
                                        value_400 = _Cell(value_399)
                                        _stmt_stack[-1].append(value_400)
                                        value_401 = local_t2p_l238_82cc8a8f4f_397
                                        value_402 = _Cell(value_401)
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_400, value_402)
                                        _stmt_stack[-1].append(value_403)
                                        local_t2p_l239_4a1fc9c484_403 = value_403
                                        _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_403)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_405 = local_t2p_l239_4a1fc9c484_403
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = local_t2p_l237_c486ecb3d7_390
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = local_t2p_l238_82cc8a8f4f_397
                                    value_410 = _Cell(value_409)
                                    _stmt_stack[-1].append(value_410)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_411 = local_t2p_l200_41909c15b8_6.get()
                                            value_412 = _Cell(value_411)
                                            value_413 = _Vector([value_412], 1)
                                            local_t2p_l240_b2de68daa3_413 = _roots.bind(_Cell(value_413))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_415 = _roots.keep(local_t2p_l240_b2de68daa3_413)
                                        value_416 = value_415
                                    value_417 = _Cell(value_416)
                                    _stmt_stack[-1].append(value_417)
                                    value_418 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_406, value_408, value_410, value_417)
                                    _stmt_stack[-1].append(value_418)
                                    value_419 = value_418
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_307:
                        value_306 = value_307
                if value_306 is not None:
                    raise value_306
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_420)
                raise _Return(value_420)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l241_ea025e53d8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l242_b6edf2537f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l246_0cb76d6b74_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l243_ca8ea9adc4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l244_a1c0e986e2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l245_2dbae27358_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l246_0cb76d6b74_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l246_0cb76d6b74_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a = True
    with state._heap.frame(state, (local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l248_babe08786a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l250_56655f14ae_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l247_8ba40fafca_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l250_56655f14ae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d(state, value_6, value_8, value_10, value_15)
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

def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_f06906444e(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_f06906444e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_volatile_ts:1743")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("createVolatile")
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
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a), (state, ))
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_volatile_ts:2149")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isVolatile")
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
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b), (state, ))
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2, local_t2p_l254_9eb1c5a67d_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded = True
    with state._heap.frame(state, (local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2, local_t2p_l254_9eb1c5a67d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l252_8ef0626be3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l254_9eb1c5a67d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l251_ee109d0e5e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l254_9eb1c5a67d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_volatile_ts:2585")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("volatileEntries")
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
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded), (state, ))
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d = True
    with state._heap.frame(state, (local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l256_f6bd75e590_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l258_e93f55970c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l255_f3b5395029_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l258_e93f55970c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l258_e93f55970c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_volatile_ts:3505")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("updateVolatile")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d), (state, ))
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

_linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1 = False
def fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1"
    global _linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7), (state, ))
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
                value_10 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd), (state, ))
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
                value_19 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cosmokit/src/volatile.ts")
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

_linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5 = False
def fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("write")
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

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f = True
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

def fn_vendor_cosmokit_src_volatile_ts__initial_2a303eb404(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts__initial_2a303eb404"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1(state)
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
