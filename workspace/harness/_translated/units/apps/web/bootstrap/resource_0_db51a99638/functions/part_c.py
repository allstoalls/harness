# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_fn_205____54ebaf05b7 = False
def fn_resource_0_mjs_t2p_fn_205____54ebaf05b7(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_205____54ebaf05b7"
    global _linked_fn_resource_0_mjs_t2p_fn_205____54ebaf05b7, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_205____54ebaf05b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_205____54ebaf05b7 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4,)) as _roots:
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
                                value_6 = local_t2p_l15_c11a0aeb31_4.get()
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
                                local_t2p_l16_0ee134e0ea_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_11)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = local_t2p_l16_0ee134e0ea_11
                            value_14 = value_13.tag
                            value_15 = value_14 == 0
                            value_16 = value_15
                            if not value_15:
                                value_17 = local_t2p_l16_0ee134e0ea_11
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
                                        value_22 = local_t2p_l16_0ee134e0ea_11
                                        local_t2p_l17_abcbcd630c_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_22)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = local_t2p_l17_abcbcd630c_22
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = "toUpperCase"
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_25, value_28)
                                        _stmt_stack[-1].append(value_29)
                                        local_t2p_l18_8601e4b9fd_29 = value_29
                                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_29)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l17_abcbcd630c_22
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l18_8601e4b9fd_29
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_32, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        local_t2p_l19_4c1a73dcb3_35 = value_35
                                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_35)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = local_t2p_l19_4c1a73dcb3_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l17_abcbcd630c_22
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l18_8601e4b9fd_29
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_43 = _Vector([], 0)
                                            local_t2p_l20_414de710bd_43 = _roots.bind(_Cell(value_43))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_45 = _roots.keep(local_t2p_l20_414de710bd_43)
                                        value_46 = value_45
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_38, value_40, value_42, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = value_48
                                value_20 = value_49
                            value_50 = _roots.keep(value_20)
                        local_t2p_l21_5df930dc86_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l21_5df930dc86_50
                    value_53 = value_52.tag
                    value_54 = value_53 == 0
                    value_55 = value_54
                    if not value_54:
                        value_56 = local_t2p_l21_5df930dc86_50
                        value_57 = value_56.tag
                        value_58 = value_57 == 1
                        value_55 = value_58
                    if value_55:
                        value_60 = ""
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_59 = value_61
                    else:
                        value_62 = local_t2p_l21_5df930dc86_50
                        value_59 = value_62
                    value_63 = _roots.keep(value_59)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_64)
                value_66 = "use" + value_65
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l15_c11a0aeb31_4.get()
                        local_t2p_l22_ac72df1520_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l22_ac72df1520_67)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l22_ac72df1520_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "slice"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l23_70c7383ef8_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l22_ac72df1520_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l23_70c7383ef8_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l24_80c640f929_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l24_80c640f929_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l24_80c640f929_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l22_ac72df1520_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l23_70c7383ef8_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = 1.0
                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                            value_90 = _Cell(value_89)
                            value_91 = _Vector([value_90], 1)
                            local_t2p_l25_e68f9c066f_91 = _roots.bind(_Cell(value_91))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_93 = _roots.keep(local_t2p_l25_e68f9c066f_91)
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

_linked_fn_resource_0_mjs_t2p_class_expression_371__004c2878d5 = False
def fn_resource_0_mjs_t2p_class_expression_371__004c2878d5(state):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_371__004c2878d5"
    global _linked_fn_resource_0_mjs_t2p_class_expression_371__004c2878d5, unit_2d3b924127bd, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_371__004c2878d5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_371__004c2878d5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(False)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l86_e42fdd540d_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_3)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Error")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l87_b8501ed3b0_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l86_e42fdd540d_3
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l87_b8501ed3b0_7
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        def value_14(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_371____a275097057(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_15 = capture0.get()
                                value_16 = _Cell(value_15)
                                value_17 = capture1.get()
                                value_18 = _storage._copy_1aae260824799b(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_14(value_16, value_19)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_371____a275097057, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_371____a275097057), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_14(value_11, value_13))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l87_b8501ed3b0_7
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_9, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l88_53a4f681e3_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l88_53a4f681e3_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("prototype")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l89_8ab40717a2_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l86_e42fdd540d_3
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l88_53a4f681e3_24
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
                    value_36 = local_t2p_l88_53a4f681e3_24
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

_linked_fn_resource_0_mjs_t2p_fn_929____498864e706 = False
def fn_resource_0_mjs_t2p_fn_929____498864e706(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l136_ae846fa7aa_5, local_t2p_l137_81d478ef98_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_929____498864e706"
    global _linked_fn_resource_0_mjs_t2p_fn_929____498864e706, unit_05b0e11c6767, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_929____498864e706:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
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
        _linked_fn_resource_0_mjs_t2p_fn_929____498864e706 = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l136_ae846fa7aa_5, local_t2p_l137_81d478ef98_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("options")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l138_ca7e7b6362_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("record")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l139_5521bc3a57_14 = value_14
                _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("definition")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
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
            _stmt_stack.append([])
            try:
                value_20 = _Cell("declarations")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l141_870182163f_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l138_ca7e7b6362_10.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l136_ae846fa7aa_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l139_5521bc3a57_14
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                with _roots.heap.scope_context:
                    try:
                        value_31 = local_t2p_l132_5f21fb8a24_1.get()
                        local_t2p_l142_7614050236_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l142_7614050236_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l142_7614050236_31
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "factoryRecord"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l143_6d81c35155_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l143_6d81c35155_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l142_7614050236_31
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l143_6d81c35155_38
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_41, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l144_afba9a0f90_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l144_afba9a0f90_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l142_7614050236_31
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l143_6d81c35155_38
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l138_ca7e7b6362_10.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("name")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _roots.keep(_Vector([value_58], 1))
                            local_t2p_l145_0cd52f4c23_59 = _roots.bind(_Cell(value_59))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_61 = _roots.keep(local_t2p_l145_0cd52f4c23_59)
                        value_62 = value_61
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_47, value_49, value_51, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = value_64
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l139_5521bc3a57_14
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("definition")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        value_75 = 0.0
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_75,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_74, value_79)
                value_81 = not (value_80)
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_84)
                if value_85:
                    _stmt_stack.append([])
                    try:
                        value_86 = _Cell("Error")
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(True)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_86, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l138_ca7e7b6362_10.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell("name")
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_93, value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_96)
                                value_98 = value_97 + "\" already has a definition"
                                value_99 = "slot factory \"" + value_98
                                value_100 = value_99
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_100,))
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _roots.keep(_Vector([value_102], 1))
                                local_t2p_l146_e0c98ecf34_103 = _roots.bind(_Cell(value_103))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_105 = _roots.keep(local_t2p_l146_e0c98ecf34_103)
                            value_106 = value_105
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_89, value_107)
                        _stmt_stack[-1].append(value_108)
                        raise _Thrown("_exception_1aae260824799b", value_108, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_109 = _Cell("Object")
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(True)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                                _stmt_stack[-1].append(value_111)
                                local_t2p_l147_f90dc91665_111 = value_111
                                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_111)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l147_f90dc91665_111
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = "keys"
                                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_115,))
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_114, value_117)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l148_6d4368a803_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l148_6d4368a803_118)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l147_f90dc91665_111
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l148_6d4368a803_118
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_121, value_123)
                                _stmt_stack[-1].append(value_124)
                                local_t2p_l149_a3697c3e83_124 = value_124
                                _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_124)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_126 = local_t2p_l149_a3697c3e83_124
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l147_f90dc91665_111
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l148_6d4368a803_118
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_132 = local_t2p_l138_ca7e7b6362_10.get()
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell("children")
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_135, value_136)
                                            _stmt_stack[-1].append(value_137)
                                            local_t2p_l150_e87f8ce08f_137 = value_137
                                            _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_137)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_139 = local_t2p_l150_e87f8ce08f_137
                                        value_140 = value_139.tag
                                        value_141 = value_140 == 0
                                        value_142 = value_141
                                        if not value_141:
                                            value_143 = local_t2p_l150_e87f8ce08f_137
                                            value_144 = value_143.tag
                                            value_145 = value_144 == 1
                                            value_142 = value_145
                                        if value_142:
                                            def value_147():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_148)
                                                        local_t2p_l151_9fc4f6207a_148 = value_148
                                                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_148)
                                                    value_150 = local_t2p_l151_9fc4f6207a_148
                                                    value_151 = value_150
                                                return value_151
                                            value_152 = _roots.keep(value_147())
                                            value_146 = value_152
                                        else:
                                            value_153 = local_t2p_l150_e87f8ce08f_137
                                            value_146 = value_153
                                        value_154 = _roots.keep(value_146)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _roots.keep(_Vector([value_155], 1))
                                    local_t2p_l152_3241db987f_156 = _roots.bind(_Cell(value_156))
                                value_158 = _roots.keep(local_t2p_l152_3241db987f_156)
                                value_159 = value_158
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_127, value_129, value_131, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = value_161
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_163)
                        _stmt_stack[-1].append(value_164)
                        local_t2p_l153_32630c5be0_164 = _roots.bind(_Cell(value_164))
                    _stmt_stack.append([])
                    try:
                        value_166 = local_t2p_l153_32630c5be0_164.get()
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(0.0)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_167, value_168)
                        local_t2p_l154_d6377fcd0c_169 = value_169
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_171 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_173 = local_t2p_l154_d6377fcd0c_169
                                            value_174 = value_173 >= 0.0
                                            value_175 = value_174
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_175:
                                            break
                                        try:
                                            def value_176():
                                                nonlocal local_t2p_l154_d6377fcd0c_169
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_177 = local_t2p_l153_32630c5be0_164.get()
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = local_t2p_l154_d6377fcd0c_169
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_178, value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _Cell(value_181)
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_182)
                                                        local_t2p_l155_a896252f35_183 = value_183
                                                    with _roots.heap.statement_context:
                                                        value_185 = _Cell("childRecord")
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell(False)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_185, value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        local_t2p_l156_cfe87aebb9_187 = value_187
                                                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_187)
                                                    with _roots.heap.statement_context:
                                                        value_189 = local_t2p_l156_cfe87aebb9_187
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_191 = local_t2p_l132_5f21fb8a24_1.get()
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = _Cell(value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = _Cell("records")
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_192, value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                local_t2p_l157_50fb04dc1b_194 = value_194
                                                                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_194)
                                                            with _roots.heap.statement_context:
                                                                value_196 = local_t2p_l157_50fb04dc1b_194
                                                                value_197 = _Cell(value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = "get"
                                                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_198,))
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell(value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_197, value_200)
                                                                _stmt_stack[-1].append(value_201)
                                                                local_t2p_l158_d72a5b5a82_201 = value_201
                                                                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_201)
                                                            with _roots.heap.statement_context:
                                                                value_203 = local_t2p_l157_50fb04dc1b_194
                                                                value_204 = _Cell(value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = local_t2p_l158_d72a5b5a82_201
                                                                value_206 = _Cell(value_205)
                                                                _stmt_stack[-1].append(value_206)
                                                                value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_204, value_206)
                                                                _stmt_stack[-1].append(value_207)
                                                                local_t2p_l159_6525af1b89_207 = value_207
                                                                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_207)
                                                            value_209 = local_t2p_l159_6525af1b89_207
                                                            value_210 = _Cell(value_209)
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = local_t2p_l157_50fb04dc1b_194
                                                            value_212 = _Cell(value_211)
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = local_t2p_l158_d72a5b5a82_201
                                                            value_214 = _Cell(value_213)
                                                            _stmt_stack[-1].append(value_214)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_215 = local_t2p_l155_a896252f35_183
                                                                    value_216 = value_215
                                                                    value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_216,))
                                                                    value_218 = _Cell(value_217)
                                                                    value_219 = _Vector([value_218], 1)
                                                                    local_t2p_l160_dba3228c45_219 = _roots.bind(_Cell(value_219))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_221 = _roots.keep(local_t2p_l160_dba3228c45_219)
                                                                value_222 = value_221
                                                            value_223 = _Cell(value_222)
                                                            _stmt_stack[-1].append(value_223)
                                                            value_224 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_210, value_212, value_214, value_223)
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = value_224
                                                        value_226 = _Cell(value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_190, value_226)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_228 = local_t2p_l156_cfe87aebb9_187
                                                                value_229 = _Cell(value_228)
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                                                                _stmt_stack[-1].append(value_230)
                                                                local_t2p_l161_56399994a4_230 = value_230
                                                                _roots.scopes[-1].append(local_t2p_l161_56399994a4_230)
                                                            value_232 = local_t2p_l161_56399994a4_230
                                                            value_233 = value_232.tag
                                                            value_234 = value_233 == 0
                                                            value_235 = value_234
                                                            if not value_234:
                                                                value_236 = local_t2p_l161_56399994a4_230
                                                                value_237 = value_236.tag
                                                                value_238 = value_237 == 1
                                                                value_235 = value_238
                                                            if value_235:
                                                                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                _stmt_stack[-1].append(value_240)
                                                                value_239 = value_240
                                                            else:
                                                                value_241 = local_t2p_l161_56399994a4_230
                                                                value_242 = _Cell(value_241)
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = _Cell("spec")
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_242, value_243)
                                                                _stmt_stack[-1].append(value_244)
                                                                value_239 = value_244
                                                            value_245 = _roots.keep(value_239)
                                                        value_246 = _Cell(value_245)
                                                        _stmt_stack[-1].append(value_246)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_247 = 0.0
                                                                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_247,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = value_249
                                                        value_251 = _Cell(value_250)
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_246, value_251)
                                                        value_253 = not (value_252)
                                                        value_254 = value_253
                                                        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_254,))
                                                        _stmt_stack[-1].append(value_255)
                                                        value_256 = _Cell(value_255)
                                                        _stmt_stack[-1].append(value_256)
                                                        value_257 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_256)
                                                        if value_257:
                                                            with _roots.heap.statement_context:
                                                                value_258 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(True)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_258, value_259)
                                                                _stmt_stack[-1].append(value_260)
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_262 = local_t2p_l155_a896252f35_183
                                                                        value_263 = "slot \"" + value_262
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_264 = local_t2p_l156_cfe87aebb9_187
                                                                                value_265 = _Cell(value_264)
                                                                                _stmt_stack[-1].append(value_265)
                                                                                value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265)
                                                                                _stmt_stack[-1].append(value_266)
                                                                                value_267 = _Cell(value_266)
                                                                                _stmt_stack[-1].append(value_267)
                                                                                value_268 = _Cell("declaredBy")
                                                                                _stmt_stack[-1].append(value_268)
                                                                                value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_267, value_268)
                                                                                _stmt_stack[-1].append(value_269)
                                                                                local_t2p_l162_8080691cd2_269 = value_269
                                                                                _roots.scopes[-1].append(local_t2p_l162_8080691cd2_269)
                                                                            value_271 = local_t2p_l162_8080691cd2_269
                                                                            value_272 = value_271.tag
                                                                            value_273 = value_272 == 0
                                                                            value_274 = value_273
                                                                            if not value_273:
                                                                                value_275 = local_t2p_l162_8080691cd2_269
                                                                                value_276 = value_275.tag
                                                                                value_277 = value_276 == 1
                                                                                value_274 = value_277
                                                                            if value_274:
                                                                                value_279 = "an unknown entry"
                                                                                value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_279,))
                                                                                _stmt_stack[-1].append(value_280)
                                                                                value_278 = value_280
                                                                            else:
                                                                                value_281 = local_t2p_l162_8080691cd2_269
                                                                                value_278 = value_281
                                                                            value_282 = _roots.keep(value_278)
                                                                        value_283 = _Cell(value_282)
                                                                        _stmt_stack[-1].append(value_283)
                                                                        value_284 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_283)
                                                                        value_285 = value_284 + ")"
                                                                        value_286 = "\" is already declared (by " + value_285
                                                                        value_287 = value_263 + value_286
                                                                        value_288 = value_287
                                                                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_288,))
                                                                        _stmt_stack[-1].append(value_289)
                                                                        value_290 = _Cell(value_289)
                                                                        _stmt_stack[-1].append(value_290)
                                                                        value_291 = _roots.keep(_Vector([value_290], 1))
                                                                        local_t2p_l163_2b47db7f96_291 = _roots.bind(_Cell(value_291))
                                                                    value_293 = _roots.keep(local_t2p_l163_2b47db7f96_291)
                                                                    value_294 = value_293
                                                                value_295 = _Cell(value_294)
                                                                _stmt_stack[-1].append(value_295)
                                                                value_296 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_261, value_295)
                                                                _stmt_stack[-1].append(value_296)
                                                                raise _Thrown("_exception_1aae260824799b", value_296, True)
                                                        else:
                                                            pass
                                            value_176()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_297():
                                                nonlocal local_t2p_l154_d6377fcd0c_169
                                                _stmt_stack.append([])
                                                try:
                                                    value_298 = local_t2p_l153_32630c5be0_164.get()
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = _Cell(value_298)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = local_t2p_l154_d6377fcd0c_169
                                                    value_301 = value_300 + 1.0
                                                    value_302 = _Cell(value_301)
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_299, value_302)
                                                    local_t2p_l154_d6377fcd0c_169 = value_303
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_297()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_172:
                                if value_172.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l164_eedf7b2887_303 = _roots.bind(_Cell(value_172.value))
                                        with _roots.heap.statement_context:
                                            value_305 = None
                                            try:
                                                try:
                                                    def value_307():
                                                        nonlocal local_t2p_l154_d6377fcd0c_169
                                                        with _roots.heap.statement_context:
                                                            value_308 = local_t2p_l153_32630c5be0_164.get()
                                                            _stmt_stack[-1].append(value_308)
                                                            value_309 = _Cell(value_308)
                                                            _stmt_stack[-1].append(value_309)
                                                            value_310 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_309)
                                                    value_307()
                                                except _Thrown as value_306:
                                                    if value_306.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l165_e9f40e69ab_310 = _roots.bind(_Cell(value_306.value))
                                                    else:
                                                        raise
                                            except BaseException as value_306:
                                                value_305 = value_306
                                            if not isinstance(value_305, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_305):
                                                        pass
                                                except BaseException as value_306:
                                                    value_305 = value_306
                                            if value_305 is not None:
                                                raise value_305
                                        _stmt_stack.append([])
                                        try:
                                            value_312 = local_t2p_l164_eedf7b2887_303.get()
                                            _stmt_stack[-1].append(value_312)
                                            raise _Thrown("_exception_1aae260824799b", value_312, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_172:
                            value_171 = value_172
                        if not isinstance(value_171, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_171):
                                    _stmt_stack.append([])
                                    try:
                                        value_313 = local_t2p_l153_32630c5be0_164.get()
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell(value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_314)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_172:
                                value_171 = value_172
                        if value_171 is not None:
                            raise value_171
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_316 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell("store")
                        _stmt_stack[-1].append(value_320)
                        value_321 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_319, value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        with _roots.heap.scope_context:
                            try:
                                value_323 = 0.0
                                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_323,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_325)
                            value_326 = value_325
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_322, value_327)
                        value_329 = not (value_328)
                        value_330 = value_329
                        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_330,))
                        _stmt_stack[-1].append(value_331)
                        local_t2p_l166_17780fbaaa_331 = value_331
                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_331)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_333 = local_t2p_l166_17780fbaaa_331
                    value_334 = _Cell(value_333)
                    _stmt_stack[-1].append(value_334)
                    value_335 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_334)
                    if value_335:
                        value_337 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell("store")
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_340, value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_343)
                        value_345 = value_344
                        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_345,))
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = "function"
                        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_348,))
                        _stmt_stack[-1].append(value_349)
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_347, value_350)
                        value_352 = not (value_351)
                        value_353 = value_352
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_353,))
                        _stmt_stack[-1].append(value_354)
                        value_336 = value_354
                    else:
                        value_355 = local_t2p_l166_17780fbaaa_331
                        value_336 = value_355
                    value_356 = _roots.keep(value_336)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_357)
                if value_358:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_359 = _Cell("pinned")
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(False)
                            _stmt_stack[-1].append(value_360)
                            value_361 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_359, value_360)
                            _stmt_stack[-1].append(value_361)
                            local_t2p_l167_539316a31d_361 = value_361
                            _roots.scopes[-1].append(local_t2p_l167_539316a31d_361)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_363 = local_t2p_l167_539316a31d_361
                            value_364 = _Cell(value_363)
                            _stmt_stack[-1].append(value_364)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_365 = local_t2p_l132_5f21fb8a24_1.get()
                                    _stmt_stack[-1].append(value_365)
                                    value_366 = _Cell(value_365)
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = _Cell("handleScopes")
                                    _stmt_stack[-1].append(value_367)
                                    value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_366, value_367)
                                    _stmt_stack[-1].append(value_368)
                                    local_t2p_l168_b0cb593167_368 = value_368
                                    _roots.scopes[-1].append(local_t2p_l168_b0cb593167_368)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_370 = local_t2p_l168_b0cb593167_368
                                    value_371 = _Cell(value_370)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = "get"
                                    value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_372,))
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_371, value_374)
                                    _stmt_stack[-1].append(value_375)
                                    local_t2p_l169_cfb1510321_375 = value_375
                                    _roots.scopes[-1].append(local_t2p_l169_cfb1510321_375)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_377 = local_t2p_l168_b0cb593167_368
                                    value_378 = _Cell(value_377)
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = local_t2p_l169_cfb1510321_375
                                    value_380 = _Cell(value_379)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_378, value_380)
                                    _stmt_stack[-1].append(value_381)
                                    local_t2p_l170_ee05324780_381 = value_381
                                    _roots.scopes[-1].append(local_t2p_l170_ee05324780_381)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_383 = local_t2p_l170_ee05324780_381
                                value_384 = _Cell(value_383)
                                _stmt_stack[-1].append(value_384)
                                value_385 = local_t2p_l168_b0cb593167_368
                                value_386 = _Cell(value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = local_t2p_l169_cfb1510321_375
                                value_388 = _Cell(value_387)
                                _stmt_stack[-1].append(value_388)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_389 = local_t2p_l138_ca7e7b6362_10.get()
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = _Cell(value_389)
                                        _stmt_stack[-1].append(value_390)
                                        value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = _Cell(value_391)
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = _Cell("store")
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_392, value_393)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = _Cell(value_394)
                                        _stmt_stack[-1].append(value_395)
                                        value_396 = _roots.keep(_Vector([value_395], 1))
                                        local_t2p_l171_a234491217_396 = _roots.bind(_Cell(value_396))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_398 = _roots.keep(local_t2p_l171_a234491217_396)
                                    value_399 = value_398
                                value_400 = _Cell(value_399)
                                _stmt_stack[-1].append(value_400)
                                value_401 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_384, value_386, value_388, value_400)
                                _stmt_stack[-1].append(value_401)
                                value_402 = value_401
                            value_403 = _Cell(value_402)
                            _stmt_stack[-1].append(value_403)
                            value_404 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_364, value_403)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_405 = local_t2p_l167_539316a31d_361
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_406)
                                    _stmt_stack[-1].append(value_407)
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_409 = 0.0
                                            value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_409,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = value_411
                                    value_413 = _Cell(value_412)
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_408, value_413)
                                    value_415 = not (value_414)
                                    value_416 = value_415
                                    value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_416,))
                                    _stmt_stack[-1].append(value_417)
                                    local_t2p_l172_329f1406cf_417 = value_417
                                    _roots.scopes[-1].append(local_t2p_l172_329f1406cf_417)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_419 = local_t2p_l172_329f1406cf_417
                                value_420 = _Cell(value_419)
                                _stmt_stack[-1].append(value_420)
                                value_421 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_420)
                                if value_421:
                                    value_423 = local_t2p_l167_539316a31d_361
                                    value_424 = _Cell(value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = _Cell(value_425)
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell("scope")
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_426, value_427)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = _Cell(value_428)
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = _Cell(value_430)
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431)
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = _Cell(value_432)
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = _Cell("scope")
                                    _stmt_stack[-1].append(value_434)
                                    value_435 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_433, value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = _Cell(value_435)
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_429, value_436)
                                    value_438 = not (value_437)
                                    value_439 = value_438
                                    value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_439,))
                                    _stmt_stack[-1].append(value_440)
                                    value_422 = value_440
                                else:
                                    value_441 = local_t2p_l172_329f1406cf_417
                                    value_422 = value_441
                                value_442 = _roots.keep(value_422)
                            value_443 = _Cell(value_442)
                            _stmt_stack[-1].append(value_443)
                            value_444 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_443)
                            if value_444:
                                _stmt_stack.append([])
                                try:
                                    value_445 = _Cell("Error")
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = _Cell(True)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_445, value_446)
                                    _stmt_stack[-1].append(value_447)
                                    value_448 = _Cell(value_447)
                                    _stmt_stack[-1].append(value_448)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_449 = local_t2p_l138_ca7e7b6362_10.get()
                                            _stmt_stack[-1].append(value_449)
                                            value_450 = _Cell(value_449)
                                            _stmt_stack[-1].append(value_450)
                                            value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450)
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = _Cell(value_451)
                                            _stmt_stack[-1].append(value_452)
                                            value_453 = _Cell("name")
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_452, value_453)
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = _Cell(value_454)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_455)
                                            value_457 = value_456 + "\" (scope \""
                                            value_458 = "store handle mounted under factory \"" + value_457
                                            value_459 = local_t2p_l138_ca7e7b6362_10.get()
                                            _stmt_stack[-1].append(value_459)
                                            value_460 = _Cell(value_459)
                                            _stmt_stack[-1].append(value_460)
                                            value_461 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_460)
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = _Cell(value_461)
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = _Cell("scope")
                                            _stmt_stack[-1].append(value_463)
                                            value_464 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_462, value_463)
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = _Cell(value_464)
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_465)
                                            value_467 = value_466 + "\") is already mounted under scope \""
                                            value_468 = local_t2p_l167_539316a31d_361
                                            value_469 = _Cell(value_468)
                                            _stmt_stack[-1].append(value_469)
                                            value_470 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_469)
                                            _stmt_stack[-1].append(value_470)
                                            value_471 = _Cell(value_470)
                                            _stmt_stack[-1].append(value_471)
                                            value_472 = _Cell("scope")
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_471, value_472)
                                            _stmt_stack[-1].append(value_473)
                                            value_474 = _Cell(value_473)
                                            _stmt_stack[-1].append(value_474)
                                            value_475 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_474)
                                            value_476 = value_475 + "\" — one handle, one scope"
                                            value_477 = value_467 + value_476
                                            value_478 = value_458 + value_477
                                            value_479 = value_478
                                            value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_479,))
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = _Cell(value_480)
                                            _stmt_stack[-1].append(value_481)
                                            value_482 = _roots.keep(_Vector([value_481], 1))
                                            local_t2p_l173_06567c6827_482 = _roots.bind(_Cell(value_482))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_484 = _roots.keep(local_t2p_l173_06567c6827_482)
                                        value_485 = value_484
                                    value_486 = _Cell(value_485)
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_448, value_486)
                                    _stmt_stack[-1].append(value_487)
                                    raise _Thrown("_exception_1aae260824799b", value_487, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_488 = local_t2p_l167_539316a31d_361
                            value_489 = _Cell(value_488)
                            _stmt_stack[-1].append(value_489)
                            value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489)
                            _stmt_stack[-1].append(value_490)
                            value_491 = _Cell(value_490)
                            _stmt_stack[-1].append(value_491)
                            with _roots.heap.scope_context:
                                try:
                                    value_492 = 0.0
                                    value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_492,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_494)
                                value_495 = value_494
                            value_496 = _Cell(value_495)
                            _stmt_stack[-1].append(value_496)
                            value_497 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_491, value_496)
                            value_498 = not (value_497)
                            value_499 = value_498
                            value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_499,))
                            _stmt_stack[-1].append(value_500)
                            value_501 = _Cell(value_500)
                            _stmt_stack[-1].append(value_501)
                            value_502 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_501)
                            if value_502:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_503 = local_t2p_l167_539316a31d_361
                                            value_504 = _Cell(value_503)
                                            _stmt_stack[-1].append(value_504)
                                            value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_504)
                                            _stmt_stack[-1].append(value_505)
                                            local_t2p_l174_40543aba3e_505 = _roots.bind(_Cell(value_505))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_507 = "count"
                                            value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_507,))
                                            local_t2p_l175_9a4619eb6b_508 = _roots.bind(_Cell(value_508))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_510():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_511 = local_t2p_l174_40543aba3e_505.get()
                                                    _stmt_stack[-1].append(value_511)
                                                    value_512 = _Cell(value_511)
                                                    _stmt_stack[-1].append(value_512)
                                                    value_513 = local_t2p_l175_9a4619eb6b_508.get()
                                                    _stmt_stack[-1].append(value_513)
                                                    value_514 = _Cell(value_513)
                                                    _stmt_stack[-1].append(value_514)
                                                    value_515 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_512, value_514)
                                                    _stmt_stack[-1].append(value_515)
                                                    local_t2p_l176_e12fe5541c_515 = value_515
                                                    _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_515)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_517 = local_t2p_l176_e12fe5541c_515
                                                        value_518 = _Cell(value_517)
                                                        _stmt_stack[-1].append(value_518)
                                                        value_519 = 1.0
                                                        value_520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_519,))
                                                        _stmt_stack[-1].append(value_520)
                                                        value_521 = _Cell(value_520)
                                                        _stmt_stack[-1].append(value_521)
                                                        value_522 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_518, value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        local_t2p_l177_6943ff4e80_522 = value_522
                                                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_522)
                                                    with _roots.heap.statement_context:
                                                        value_524 = local_t2p_l174_40543aba3e_505.get()
                                                        _stmt_stack[-1].append(value_524)
                                                        value_525 = _Cell(value_524)
                                                        _stmt_stack[-1].append(value_525)
                                                        value_526 = local_t2p_l175_9a4619eb6b_508.get()
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = _Cell(value_526)
                                                        _stmt_stack[-1].append(value_527)
                                                        value_528 = local_t2p_l177_6943ff4e80_522
                                                        value_529 = _Cell(value_528)
                                                        _stmt_stack[-1].append(value_529)
                                                        value_530 = _Cell(True)
                                                        _stmt_stack[-1].append(value_530)
                                                        value_531 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_525, value_527, value_529, value_530)
                                                    value_532 = local_t2p_l177_6943ff4e80_522
                                                    value_533 = value_532
                                                value_534 = _roots.keep(value_533)
                                            return value_534
                                        value_535 = _roots.keep(value_510())
                                        value_536 = value_535
                            else:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_537 = local_t2p_l132_5f21fb8a24_1.get()
                                            _stmt_stack[-1].append(value_537)
                                            value_538 = _Cell(value_537)
                                            _stmt_stack[-1].append(value_538)
                                            value_539 = _Cell("handleScopes")
                                            _stmt_stack[-1].append(value_539)
                                            value_540 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_538, value_539)
                                            _stmt_stack[-1].append(value_540)
                                            local_t2p_l178_3fae759af4_540 = value_540
                                            _roots.scopes[-1].append(local_t2p_l178_3fae759af4_540)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_542 = local_t2p_l178_3fae759af4_540
                                            value_543 = _Cell(value_542)
                                            _stmt_stack[-1].append(value_543)
                                            value_544 = "set"
                                            value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_544,))
                                            _stmt_stack[-1].append(value_545)
                                            value_546 = _Cell(value_545)
                                            _stmt_stack[-1].append(value_546)
                                            value_547 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_543, value_546)
                                            _stmt_stack[-1].append(value_547)
                                            local_t2p_l179_3f91bb9e57_547 = value_547
                                            _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_547)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_549 = local_t2p_l178_3fae759af4_540
                                            value_550 = _Cell(value_549)
                                            _stmt_stack[-1].append(value_550)
                                            value_551 = local_t2p_l179_3f91bb9e57_547
                                            value_552 = _Cell(value_551)
                                            _stmt_stack[-1].append(value_552)
                                            value_553 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_550, value_552)
                                            _stmt_stack[-1].append(value_553)
                                            local_t2p_l180_1b5db7117d_553 = value_553
                                            _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_553)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_555 = local_t2p_l180_1b5db7117d_553
                                        value_556 = _Cell(value_555)
                                        _stmt_stack[-1].append(value_556)
                                        value_557 = local_t2p_l178_3fae759af4_540
                                        value_558 = _Cell(value_557)
                                        _stmt_stack[-1].append(value_558)
                                        value_559 = local_t2p_l179_3f91bb9e57_547
                                        value_560 = _Cell(value_559)
                                        _stmt_stack[-1].append(value_560)
                                        def value_561():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_562 = local_t2p_l138_ca7e7b6362_10.get()
                                                    _stmt_stack[-1].append(value_562)
                                                    value_563 = _Cell(value_562)
                                                    _stmt_stack[-1].append(value_563)
                                                    value_564 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_563)
                                                    _stmt_stack[-1].append(value_564)
                                                    value_565 = _Cell(value_564)
                                                    _stmt_stack[-1].append(value_565)
                                                    value_566 = _Cell("store")
                                                    _stmt_stack[-1].append(value_566)
                                                    value_567 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_565, value_566)
                                                    _stmt_stack[-1].append(value_567)
                                                    value_568 = _Cell(value_567)
                                                    _stmt_stack[-1].append(value_568)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_569 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                            _stmt_stack[-1].append(value_569)
                                                            local_t2p_l181_d33c509333_569 = value_569
                                                            _roots.scopes[-1].append(local_t2p_l181_d33c509333_569)
                                                        with _roots.heap.statement_context:
                                                            value_571 = local_t2p_l181_d33c509333_569
                                                            value_572 = _Cell(value_571)
                                                            _stmt_stack[-1].append(value_572)
                                                            value_573 = _Cell("scope")
                                                            _stmt_stack[-1].append(value_573)
                                                            value_574 = local_t2p_l138_ca7e7b6362_10.get()
                                                            _stmt_stack[-1].append(value_574)
                                                            value_575 = _Cell(value_574)
                                                            _stmt_stack[-1].append(value_575)
                                                            value_576 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_575)
                                                            _stmt_stack[-1].append(value_576)
                                                            value_577 = _Cell(value_576)
                                                            _stmt_stack[-1].append(value_577)
                                                            value_578 = _Cell("scope")
                                                            _stmt_stack[-1].append(value_578)
                                                            value_579 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_577, value_578)
                                                            _stmt_stack[-1].append(value_579)
                                                            value_580 = _Cell(value_579)
                                                            _stmt_stack[-1].append(value_580)
                                                            value_581 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_572, value_573, value_580)
                                                        with _roots.heap.statement_context:
                                                            value_582 = local_t2p_l181_d33c509333_569
                                                            value_583 = _Cell(value_582)
                                                            _stmt_stack[-1].append(value_583)
                                                            value_584 = _Cell("count")
                                                            _stmt_stack[-1].append(value_584)
                                                            value_585 = 1.0
                                                            value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_585,))
                                                            _stmt_stack[-1].append(value_586)
                                                            value_587 = _Cell(value_586)
                                                            _stmt_stack[-1].append(value_587)
                                                            value_588 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_583, value_584, value_587)
                                                        value_589 = local_t2p_l181_d33c509333_569
                                                        value_590 = value_589
                                                    value_591 = _Cell(value_590)
                                                    _stmt_stack[-1].append(value_591)
                                                    value_592 = _roots.keep(_Vector([value_568, value_591], 2))
                                                    local_t2p_l182_cadb927072_592 = _roots.bind(_Cell(value_592))
                                                value_594 = _roots.keep(local_t2p_l182_cadb927072_592)
                                                value_595 = value_594
                                            return value_595
                                        value_596 = _roots.keep(value_561())
                                        value_597 = _Cell(value_596)
                                        _stmt_stack[-1].append(value_597)
                                        value_598 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_556, value_558, value_560, value_597)
                                        _stmt_stack[-1].append(value_598)
                                        value_599 = value_598
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_600 = local_t2p_l140_e536a2cffc_18
                value_601 = _Cell(value_600)
                _stmt_stack[-1].append(value_601)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_602 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_602)
                        local_t2p_l183_c8ce4b4dfb_602 = value_602
                        _roots.scopes[-1].append(local_t2p_l183_c8ce4b4dfb_602)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_604 = local_t2p_l183_c8ce4b4dfb_602
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = _Cell("name")
                        _stmt_stack[-1].append(value_606)
                        value_607 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_607)
                        value_608 = _Cell(value_607)
                        _stmt_stack[-1].append(value_608)
                        value_609 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_608)
                        _stmt_stack[-1].append(value_609)
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell("name")
                        _stmt_stack[-1].append(value_611)
                        value_612 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_610, value_611)
                        _stmt_stack[-1].append(value_612)
                        value_613 = _Cell(value_612)
                        _stmt_stack[-1].append(value_613)
                        value_614 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_605, value_606, value_613)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_615 = local_t2p_l183_c8ce4b4dfb_602
                        value_616 = _Cell(value_615)
                        _stmt_stack[-1].append(value_616)
                        value_617 = _Cell("component")
                        _stmt_stack[-1].append(value_617)
                        value_618 = local_t2p_l137_81d478ef98_6.get()
                        _stmt_stack[-1].append(value_618)
                        value_619 = _Cell(value_618)
                        _stmt_stack[-1].append(value_619)
                        value_620 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_616, value_617, value_619)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_621 = local_t2p_l183_c8ce4b4dfb_602
                        value_622 = _Cell(value_621)
                        _stmt_stack[-1].append(value_622)
                        value_623 = _Cell("scope")
                        _stmt_stack[-1].append(value_623)
                        value_624 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_624)
                        value_625 = _Cell(value_624)
                        _stmt_stack[-1].append(value_625)
                        value_626 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_625)
                        _stmt_stack[-1].append(value_626)
                        value_627 = _Cell(value_626)
                        _stmt_stack[-1].append(value_627)
                        value_628 = _Cell("scope")
                        _stmt_stack[-1].append(value_628)
                        value_629 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_627, value_628)
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        value_631 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_622, value_623, value_630)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_632 = local_t2p_l183_c8ce4b4dfb_602
                        value_633 = _Cell(value_632)
                        _stmt_stack[-1].append(value_633)
                        value_634 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_634)
                        value_635 = _Cell(value_634)
                        _stmt_stack[-1].append(value_635)
                        value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635)
                        _stmt_stack[-1].append(value_636)
                        value_637 = _Cell(value_636)
                        _stmt_stack[-1].append(value_637)
                        value_638 = _Cell("inline")
                        _stmt_stack[-1].append(value_638)
                        value_639 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_637, value_638)
                        _stmt_stack[-1].append(value_639)
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = 0.0
                                value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_641,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_643)
                            value_644 = value_643
                        value_645 = _Cell(value_644)
                        _stmt_stack[-1].append(value_645)
                        value_646 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_640, value_645)
                        value_647 = value_646
                        value_648 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_647,))
                        _stmt_stack[-1].append(value_648)
                        value_649 = _Cell(value_648)
                        _stmt_stack[-1].append(value_649)
                        value_650 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_649)
                        if value_650:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_652 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_652)
                                    local_t2p_l184_b59a86a168_652 = value_652
                                    _roots.scopes[-1].append(local_t2p_l184_b59a86a168_652)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_654 = local_t2p_l184_b59a86a168_652
                                value_655 = value_654
                            value_651 = value_655
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_656 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_656)
                                    local_t2p_l185_cf50a3ed13_656 = value_656
                                    _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_656)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_658 = local_t2p_l185_cf50a3ed13_656
                                    value_659 = _Cell(value_658)
                                    _stmt_stack[-1].append(value_659)
                                    value_660 = _Cell("inline")
                                    _stmt_stack[-1].append(value_660)
                                    value_661 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_661)
                                    value_662 = _Cell(value_661)
                                    _stmt_stack[-1].append(value_662)
                                    value_663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_662)
                                    _stmt_stack[-1].append(value_663)
                                    value_664 = _Cell(value_663)
                                    _stmt_stack[-1].append(value_664)
                                    value_665 = _Cell("inline")
                                    _stmt_stack[-1].append(value_665)
                                    value_666 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_664, value_665)
                                    _stmt_stack[-1].append(value_666)
                                    value_667 = _Cell(value_666)
                                    _stmt_stack[-1].append(value_667)
                                    value_668 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_659, value_660, value_667)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_669 = local_t2p_l185_cf50a3ed13_656
                                value_670 = value_669
                            value_651 = value_670
                        value_671 = _Cell(value_651)
                        _stmt_stack[-1].append(value_671)
                        value_672 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_633, value_671)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_673 = local_t2p_l183_c8ce4b4dfb_602
                        value_674 = _Cell(value_673)
                        _stmt_stack[-1].append(value_674)
                        value_675 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_675)
                        value_676 = _Cell(value_675)
                        _stmt_stack[-1].append(value_676)
                        value_677 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_676)
                        _stmt_stack[-1].append(value_677)
                        value_678 = _Cell(value_677)
                        _stmt_stack[-1].append(value_678)
                        value_679 = _Cell("children")
                        _stmt_stack[-1].append(value_679)
                        value_680 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_678, value_679)
                        _stmt_stack[-1].append(value_680)
                        value_681 = _Cell(value_680)
                        _stmt_stack[-1].append(value_681)
                        with _roots.heap.scope_context:
                            try:
                                value_682 = 0.0
                                value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_682,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_684)
                            value_685 = value_684
                        value_686 = _Cell(value_685)
                        _stmt_stack[-1].append(value_686)
                        value_687 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_681, value_686)
                        value_688 = value_687
                        value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_688,))
                        _stmt_stack[-1].append(value_689)
                        value_690 = _Cell(value_689)
                        _stmt_stack[-1].append(value_690)
                        value_691 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_690)
                        if value_691:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_693 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_693)
                                    local_t2p_l186_9ff616a9ae_693 = value_693
                                    _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_693)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_695 = local_t2p_l186_9ff616a9ae_693
                                value_696 = value_695
                            value_692 = value_696
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_697 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_697)
                                    local_t2p_l187_a8ac76b31e_697 = value_697
                                    _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_697)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_699 = local_t2p_l187_a8ac76b31e_697
                                    value_700 = _Cell(value_699)
                                    _stmt_stack[-1].append(value_700)
                                    value_701 = _Cell("children")
                                    _stmt_stack[-1].append(value_701)
                                    value_702 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_702)
                                    value_703 = _Cell(value_702)
                                    _stmt_stack[-1].append(value_703)
                                    value_704 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_703)
                                    _stmt_stack[-1].append(value_704)
                                    value_705 = _Cell(value_704)
                                    _stmt_stack[-1].append(value_705)
                                    value_706 = _Cell("children")
                                    _stmt_stack[-1].append(value_706)
                                    value_707 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_705, value_706)
                                    _stmt_stack[-1].append(value_707)
                                    value_708 = _Cell(value_707)
                                    _stmt_stack[-1].append(value_708)
                                    value_709 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_700, value_701, value_708)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_710 = local_t2p_l187_a8ac76b31e_697
                                value_711 = value_710
                            value_692 = value_711
                        value_712 = _Cell(value_692)
                        _stmt_stack[-1].append(value_712)
                        value_713 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_674, value_712)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_714 = local_t2p_l183_c8ce4b4dfb_602
                        value_715 = _Cell(value_714)
                        _stmt_stack[-1].append(value_715)
                        value_716 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_716)
                        value_717 = _Cell(value_716)
                        _stmt_stack[-1].append(value_717)
                        value_718 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_717)
                        _stmt_stack[-1].append(value_718)
                        value_719 = _Cell(value_718)
                        _stmt_stack[-1].append(value_719)
                        value_720 = _Cell("store")
                        _stmt_stack[-1].append(value_720)
                        value_721 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_719, value_720)
                        _stmt_stack[-1].append(value_721)
                        value_722 = _Cell(value_721)
                        _stmt_stack[-1].append(value_722)
                        with _roots.heap.scope_context:
                            try:
                                value_723 = 0.0
                                value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_723,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_725 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_725)
                            value_726 = value_725
                        value_727 = _Cell(value_726)
                        _stmt_stack[-1].append(value_727)
                        value_728 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_722, value_727)
                        value_729 = value_728
                        value_730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_729,))
                        _stmt_stack[-1].append(value_730)
                        value_731 = _Cell(value_730)
                        _stmt_stack[-1].append(value_731)
                        value_732 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_731)
                        if value_732:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_734 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_734)
                                    local_t2p_l188_42f5e9db0d_734 = value_734
                                    _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_734)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_736 = local_t2p_l188_42f5e9db0d_734
                                value_737 = value_736
                            value_733 = value_737
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_738 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_738)
                                    local_t2p_l189_8a5c294126_738 = value_738
                                    _roots.scopes[-1].append(local_t2p_l189_8a5c294126_738)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_740 = local_t2p_l189_8a5c294126_738
                                    value_741 = _Cell(value_740)
                                    _stmt_stack[-1].append(value_741)
                                    value_742 = _Cell("store")
                                    _stmt_stack[-1].append(value_742)
                                    value_743 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_743)
                                    value_744 = _Cell(value_743)
                                    _stmt_stack[-1].append(value_744)
                                    value_745 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_744)
                                    _stmt_stack[-1].append(value_745)
                                    value_746 = _Cell(value_745)
                                    _stmt_stack[-1].append(value_746)
                                    value_747 = _Cell("store")
                                    _stmt_stack[-1].append(value_747)
                                    value_748 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_746, value_747)
                                    _stmt_stack[-1].append(value_748)
                                    value_749 = _Cell(value_748)
                                    _stmt_stack[-1].append(value_749)
                                    value_750 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_741, value_742, value_749)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_751 = local_t2p_l189_8a5c294126_738
                                value_752 = value_751
                            value_733 = value_752
                        value_753 = _Cell(value_733)
                        _stmt_stack[-1].append(value_753)
                        value_754 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_715, value_753)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_755 = local_t2p_l183_c8ce4b4dfb_602
                        value_756 = _Cell(value_755)
                        _stmt_stack[-1].append(value_756)
                        value_757 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_757)
                        value_758 = _Cell(value_757)
                        _stmt_stack[-1].append(value_758)
                        value_759 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_758)
                        _stmt_stack[-1].append(value_759)
                        value_760 = _Cell(value_759)
                        _stmt_stack[-1].append(value_760)
                        value_761 = _Cell("inject")
                        _stmt_stack[-1].append(value_761)
                        value_762 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_760, value_761)
                        _stmt_stack[-1].append(value_762)
                        value_763 = _Cell(value_762)
                        _stmt_stack[-1].append(value_763)
                        with _roots.heap.scope_context:
                            try:
                                value_764 = 0.0
                                value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_764,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_766)
                            value_767 = value_766
                        value_768 = _Cell(value_767)
                        _stmt_stack[-1].append(value_768)
                        value_769 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_763, value_768)
                        value_770 = value_769
                        value_771 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_770,))
                        _stmt_stack[-1].append(value_771)
                        value_772 = _Cell(value_771)
                        _stmt_stack[-1].append(value_772)
                        value_773 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_772)
                        if value_773:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_775 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_775)
                                    local_t2p_l190_f685e4f0ec_775 = value_775
                                    _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_775)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_777 = local_t2p_l190_f685e4f0ec_775
                                value_778 = value_777
                            value_774 = value_778
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_779 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_779)
                                    local_t2p_l191_cb775d94fb_779 = value_779
                                    _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_779)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_781 = local_t2p_l191_cb775d94fb_779
                                    value_782 = _Cell(value_781)
                                    _stmt_stack[-1].append(value_782)
                                    value_783 = _Cell("inject")
                                    _stmt_stack[-1].append(value_783)
                                    value_784 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_784)
                                    value_785 = _Cell(value_784)
                                    _stmt_stack[-1].append(value_785)
                                    value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785)
                                    _stmt_stack[-1].append(value_786)
                                    value_787 = _Cell(value_786)
                                    _stmt_stack[-1].append(value_787)
                                    value_788 = _Cell("inject")
                                    _stmt_stack[-1].append(value_788)
                                    value_789 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_787, value_788)
                                    _stmt_stack[-1].append(value_789)
                                    value_790 = _Cell(value_789)
                                    _stmt_stack[-1].append(value_790)
                                    value_791 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_782, value_783, value_790)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_792 = local_t2p_l191_cb775d94fb_779
                                value_793 = value_792
                            value_774 = value_793
                        value_794 = _Cell(value_774)
                        _stmt_stack[-1].append(value_794)
                        value_795 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_756, value_794)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_796 = local_t2p_l183_c8ce4b4dfb_602
                        value_797 = _Cell(value_796)
                        _stmt_stack[-1].append(value_797)
                        value_798 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_798)
                        value_799 = _Cell(value_798)
                        _stmt_stack[-1].append(value_799)
                        value_800 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_799)
                        _stmt_stack[-1].append(value_800)
                        value_801 = _Cell(value_800)
                        _stmt_stack[-1].append(value_801)
                        value_802 = _Cell("locale")
                        _stmt_stack[-1].append(value_802)
                        value_803 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_801, value_802)
                        _stmt_stack[-1].append(value_803)
                        value_804 = _Cell(value_803)
                        _stmt_stack[-1].append(value_804)
                        with _roots.heap.scope_context:
                            try:
                                value_805 = 0.0
                                value_806 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_805,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_807)
                            value_808 = value_807
                        value_809 = _Cell(value_808)
                        _stmt_stack[-1].append(value_809)
                        value_810 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_804, value_809)
                        value_811 = value_810
                        value_812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_811,))
                        _stmt_stack[-1].append(value_812)
                        value_813 = _Cell(value_812)
                        _stmt_stack[-1].append(value_813)
                        value_814 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_813)
                        if value_814:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_816 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_816)
                                    local_t2p_l192_b4c235048b_816 = value_816
                                    _roots.scopes[-1].append(local_t2p_l192_b4c235048b_816)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_818 = local_t2p_l192_b4c235048b_816
                                value_819 = value_818
                            value_815 = value_819
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_820 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_820)
                                    local_t2p_l193_447a231ebb_820 = value_820
                                    _roots.scopes[-1].append(local_t2p_l193_447a231ebb_820)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_822 = local_t2p_l193_447a231ebb_820
                                    value_823 = _Cell(value_822)
                                    _stmt_stack[-1].append(value_823)
                                    value_824 = _Cell("locale")
                                    _stmt_stack[-1].append(value_824)
                                    value_825 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_825)
                                    value_826 = _Cell(value_825)
                                    _stmt_stack[-1].append(value_826)
                                    value_827 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_826)
                                    _stmt_stack[-1].append(value_827)
                                    value_828 = _Cell(value_827)
                                    _stmt_stack[-1].append(value_828)
                                    value_829 = _Cell("locale")
                                    _stmt_stack[-1].append(value_829)
                                    value_830 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_828, value_829)
                                    _stmt_stack[-1].append(value_830)
                                    value_831 = _Cell(value_830)
                                    _stmt_stack[-1].append(value_831)
                                    value_832 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_823, value_824, value_831)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_833 = local_t2p_l193_447a231ebb_820
                                value_834 = value_833
                            value_815 = value_834
                        value_835 = _Cell(value_815)
                        _stmt_stack[-1].append(value_835)
                        value_836 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_797, value_835)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_837 = local_t2p_l183_c8ce4b4dfb_602
                        value_838 = _Cell(value_837)
                        _stmt_stack[-1].append(value_838)
                        value_839 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_839)
                        value_840 = _Cell(value_839)
                        _stmt_stack[-1].append(value_840)
                        value_841 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_840)
                        _stmt_stack[-1].append(value_841)
                        value_842 = _Cell(value_841)
                        _stmt_stack[-1].append(value_842)
                        value_843 = _Cell("slots")
                        _stmt_stack[-1].append(value_843)
                        value_844 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_842, value_843)
                        _stmt_stack[-1].append(value_844)
                        value_845 = _Cell(value_844)
                        _stmt_stack[-1].append(value_845)
                        with _roots.heap.scope_context:
                            try:
                                value_846 = 0.0
                                value_847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_846,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_848)
                            value_849 = value_848
                        value_850 = _Cell(value_849)
                        _stmt_stack[-1].append(value_850)
                        value_851 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_845, value_850)
                        value_852 = value_851
                        value_853 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_852,))
                        _stmt_stack[-1].append(value_853)
                        value_854 = _Cell(value_853)
                        _stmt_stack[-1].append(value_854)
                        value_855 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_854)
                        if value_855:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_857 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_857)
                                    local_t2p_l194_cfeac37c04_857 = value_857
                                    _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_857)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_859 = local_t2p_l194_cfeac37c04_857
                                value_860 = value_859
                            value_856 = value_860
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_861 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_861)
                                    local_t2p_l195_c327a541d6_861 = value_861
                                    _roots.scopes[-1].append(local_t2p_l195_c327a541d6_861)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_863 = local_t2p_l195_c327a541d6_861
                                    value_864 = _Cell(value_863)
                                    _stmt_stack[-1].append(value_864)
                                    value_865 = _Cell("slots")
                                    _stmt_stack[-1].append(value_865)
                                    value_866 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_866)
                                    value_867 = _Cell(value_866)
                                    _stmt_stack[-1].append(value_867)
                                    value_868 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_867)
                                    _stmt_stack[-1].append(value_868)
                                    value_869 = _Cell(value_868)
                                    _stmt_stack[-1].append(value_869)
                                    value_870 = _Cell("slots")
                                    _stmt_stack[-1].append(value_870)
                                    value_871 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_869, value_870)
                                    _stmt_stack[-1].append(value_871)
                                    value_872 = _Cell(value_871)
                                    _stmt_stack[-1].append(value_872)
                                    value_873 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_864, value_865, value_872)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_874 = local_t2p_l195_c327a541d6_861
                                value_875 = value_874
                            value_856 = value_875
                        value_876 = _Cell(value_856)
                        _stmt_stack[-1].append(value_876)
                        value_877 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_838, value_876)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_878 = local_t2p_l183_c8ce4b4dfb_602
                        value_879 = _Cell(value_878)
                        _stmt_stack[-1].append(value_879)
                        value_880 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_880)
                        value_881 = _Cell(value_880)
                        _stmt_stack[-1].append(value_881)
                        value_882 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_881)
                        _stmt_stack[-1].append(value_882)
                        value_883 = _Cell(value_882)
                        _stmt_stack[-1].append(value_883)
                        value_884 = _Cell("registrant")
                        _stmt_stack[-1].append(value_884)
                        value_885 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_883, value_884)
                        _stmt_stack[-1].append(value_885)
                        value_886 = _Cell(value_885)
                        _stmt_stack[-1].append(value_886)
                        with _roots.heap.scope_context:
                            try:
                                value_887 = 0.0
                                value_888 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_887,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_889 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_889)
                            value_890 = value_889
                        value_891 = _Cell(value_890)
                        _stmt_stack[-1].append(value_891)
                        value_892 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_886, value_891)
                        value_893 = value_892
                        value_894 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_893,))
                        _stmt_stack[-1].append(value_894)
                        value_895 = _Cell(value_894)
                        _stmt_stack[-1].append(value_895)
                        value_896 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_895)
                        if value_896:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_898 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_898)
                                    local_t2p_l196_c7afb23433_898 = value_898
                                    _roots.scopes[-1].append(local_t2p_l196_c7afb23433_898)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_900 = local_t2p_l196_c7afb23433_898
                                value_901 = value_900
                            value_897 = value_901
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_902 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_902)
                                    local_t2p_l197_205f8a75d2_902 = value_902
                                    _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_902)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_904 = local_t2p_l197_205f8a75d2_902
                                    value_905 = _Cell(value_904)
                                    _stmt_stack[-1].append(value_905)
                                    value_906 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_906)
                                    value_907 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_907)
                                    value_908 = _Cell(value_907)
                                    _stmt_stack[-1].append(value_908)
                                    value_909 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_908)
                                    _stmt_stack[-1].append(value_909)
                                    value_910 = _Cell(value_909)
                                    _stmt_stack[-1].append(value_910)
                                    value_911 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_911)
                                    value_912 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_910, value_911)
                                    _stmt_stack[-1].append(value_912)
                                    value_913 = _Cell(value_912)
                                    _stmt_stack[-1].append(value_913)
                                    value_914 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_905, value_906, value_913)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_915 = local_t2p_l197_205f8a75d2_902
                                value_916 = value_915
                            value_897 = value_916
                        value_917 = _Cell(value_897)
                        _stmt_stack[-1].append(value_917)
                        value_918 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_879, value_917)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_919 = local_t2p_l183_c8ce4b4dfb_602
                        value_920 = _Cell(value_919)
                        _stmt_stack[-1].append(value_920)
                        value_921 = local_t2p_l138_ca7e7b6362_10.get()
                        _stmt_stack[-1].append(value_921)
                        value_922 = _Cell(value_921)
                        _stmt_stack[-1].append(value_922)
                        value_923 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_922)
                        _stmt_stack[-1].append(value_923)
                        value_924 = _Cell(value_923)
                        _stmt_stack[-1].append(value_924)
                        value_925 = _Cell("module")
                        _stmt_stack[-1].append(value_925)
                        value_926 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_924, value_925)
                        _stmt_stack[-1].append(value_926)
                        value_927 = _Cell(value_926)
                        _stmt_stack[-1].append(value_927)
                        with _roots.heap.scope_context:
                            try:
                                value_928 = 0.0
                                value_929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_928,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_930 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_930)
                            value_931 = value_930
                        value_932 = _Cell(value_931)
                        _stmt_stack[-1].append(value_932)
                        value_933 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_927, value_932)
                        value_934 = value_933
                        value_935 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_934,))
                        _stmt_stack[-1].append(value_935)
                        value_936 = _Cell(value_935)
                        _stmt_stack[-1].append(value_936)
                        value_937 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_936)
                        if value_937:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_939 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_939)
                                    local_t2p_l198_da5bf2b888_939 = value_939
                                    _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_939)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_941 = local_t2p_l198_da5bf2b888_939
                                value_942 = value_941
                            value_938 = value_942
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_943 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_943)
                                    local_t2p_l199_7c77063e68_943 = value_943
                                    _roots.scopes[-1].append(local_t2p_l199_7c77063e68_943)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_945 = local_t2p_l199_7c77063e68_943
                                    value_946 = _Cell(value_945)
                                    _stmt_stack[-1].append(value_946)
                                    value_947 = _Cell("module")
                                    _stmt_stack[-1].append(value_947)
                                    value_948 = local_t2p_l138_ca7e7b6362_10.get()
                                    _stmt_stack[-1].append(value_948)
                                    value_949 = _Cell(value_948)
                                    _stmt_stack[-1].append(value_949)
                                    value_950 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_949)
                                    _stmt_stack[-1].append(value_950)
                                    value_951 = _Cell(value_950)
                                    _stmt_stack[-1].append(value_951)
                                    value_952 = _Cell("module")
                                    _stmt_stack[-1].append(value_952)
                                    value_953 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_951, value_952)
                                    _stmt_stack[-1].append(value_953)
                                    value_954 = _Cell(value_953)
                                    _stmt_stack[-1].append(value_954)
                                    value_955 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_946, value_947, value_954)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_956 = local_t2p_l199_7c77063e68_943
                                value_957 = value_956
                            value_938 = value_957
                        value_958 = _Cell(value_938)
                        _stmt_stack[-1].append(value_958)
                        value_959 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_920, value_958)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_960 = local_t2p_l183_c8ce4b4dfb_602
                    value_961 = value_960
                value_962 = _Cell(value_961)
                _stmt_stack[-1].append(value_962)
                value_963 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_601, value_962)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_964 = local_t2p_l139_5521bc3a57_14
                        value_965 = _Cell(value_964)
                        _stmt_stack[-1].append(value_965)
                        value_966 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_965)
                        _stmt_stack[-1].append(value_966)
                        local_t2p_l200_41909c15b8_966 = value_966
                        _roots.scopes[-1].append(local_t2p_l200_41909c15b8_966)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_968 = "definition"
                        value_969 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_968,))
                        local_t2p_l201_6cec617665_969 = value_969
                        _roots.scopes[-1].append(local_t2p_l201_6cec617665_969)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_971 = local_t2p_l140_e536a2cffc_18
                            value_972 = _Cell(value_971)
                            _stmt_stack[-1].append(value_972)
                            value_973 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_972)
                            _stmt_stack[-1].append(value_973)
                            local_t2p_l202_29620d5fd4_973 = value_973
                            _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_973)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_975 = local_t2p_l200_41909c15b8_966
                            value_976 = _Cell(value_975)
                            _stmt_stack[-1].append(value_976)
                            value_977 = local_t2p_l201_6cec617665_969
                            value_978 = _Cell(value_977)
                            _stmt_stack[-1].append(value_978)
                            value_979 = local_t2p_l202_29620d5fd4_973
                            value_980 = _Cell(value_979)
                            _stmt_stack[-1].append(value_980)
                            value_981 = _Cell(True)
                            _stmt_stack[-1].append(value_981)
                            value_982 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_976, value_978, value_980, value_981)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_983 = local_t2p_l202_29620d5fd4_973
                        value_984 = value_983
                    value_985 = _roots.keep(value_984)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_986 = local_t2p_l132_5f21fb8a24_1.get()
                        local_t2p_l203_4e0e49947a_986 = value_986
                        _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_986)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_988 = local_t2p_l203_4e0e49947a_986
                        value_989 = _Cell(value_988)
                        _stmt_stack[-1].append(value_989)
                        value_990 = "markFactoryDirty"
                        value_991 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_990,))
                        _stmt_stack[-1].append(value_991)
                        value_992 = _Cell(value_991)
                        _stmt_stack[-1].append(value_992)
                        value_993 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_989, value_992)
                        _stmt_stack[-1].append(value_993)
                        local_t2p_l204_5d2babe075_993 = value_993
                        _roots.scopes[-1].append(local_t2p_l204_5d2babe075_993)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_995 = local_t2p_l203_4e0e49947a_986
                        value_996 = _Cell(value_995)
                        _stmt_stack[-1].append(value_996)
                        value_997 = local_t2p_l204_5d2babe075_993
                        value_998 = _Cell(value_997)
                        _stmt_stack[-1].append(value_998)
                        value_999 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_996, value_998)
                        _stmt_stack[-1].append(value_999)
                        local_t2p_l205_1523613f66_999 = value_999
                        _roots.scopes[-1].append(local_t2p_l205_1523613f66_999)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1001 = local_t2p_l205_1523613f66_999
                    value_1002 = _Cell(value_1001)
                    _stmt_stack[-1].append(value_1002)
                    value_1003 = local_t2p_l203_4e0e49947a_986
                    value_1004 = _Cell(value_1003)
                    _stmt_stack[-1].append(value_1004)
                    value_1005 = local_t2p_l204_5d2babe075_993
                    value_1006 = _Cell(value_1005)
                    _stmt_stack[-1].append(value_1006)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1007 = local_t2p_l139_5521bc3a57_14
                            value_1008 = _Cell(value_1007)
                            _stmt_stack[-1].append(value_1008)
                            value_1009 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1008)
                            _stmt_stack[-1].append(value_1009)
                            value_1010 = _Cell(value_1009)
                            _stmt_stack[-1].append(value_1010)
                            value_1011 = _roots.keep(_Vector([value_1010], 1))
                            local_t2p_l206_5d7f623191_1011 = _roots.bind(_Cell(value_1011))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1013 = _roots.keep(local_t2p_l206_5d7f623191_1011)
                        value_1014 = value_1013
                    value_1015 = _Cell(value_1014)
                    _stmt_stack[-1].append(value_1015)
                    value_1016 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1002, value_1004, value_1006, value_1015)
                    _stmt_stack[-1].append(value_1016)
                    value_1017 = value_1016
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1018 = local_t2p_l141_870182163f_22.get()
                _stmt_stack[-1].append(value_1018)
                value_1019 = _Cell(value_1018)
                _stmt_stack[-1].append(value_1019)
                with _roots.heap.scope_context:
                    try:
                        value_1020 = _Vector([], 0)
                        local_t2p_l207_f203ca8f52_1020 = _roots.bind(_Cell(value_1020))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1022 = _roots.keep(local_t2p_l207_f203ca8f52_1020)
                    value_1023 = value_1022
                value_1024 = _Cell(value_1023)
                _stmt_stack[-1].append(value_1024)
                value_1025 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_1024)
                _stmt_stack[-1].append(value_1025)
                value_1026 = _Cell(value_1025)
                _stmt_stack[-1].append(value_1026)
                value_1027 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1019, value_1026)
            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1028 = _Cell("Object")
                                _stmt_stack[-1].append(value_1028)
                                value_1029 = _Cell(True)
                                _stmt_stack[-1].append(value_1029)
                                value_1030 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1028, value_1029)
                                _stmt_stack[-1].append(value_1030)
                                local_t2p_l208_22c452a454_1030 = value_1030
                                _roots.scopes[-1].append(local_t2p_l208_22c452a454_1030)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1032 = local_t2p_l208_22c452a454_1030
                                value_1033 = _Cell(value_1032)
                                _stmt_stack[-1].append(value_1033)
                                value_1034 = "entries"
                                value_1035 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1034,))
                                _stmt_stack[-1].append(value_1035)
                                value_1036 = _Cell(value_1035)
                                _stmt_stack[-1].append(value_1036)
                                value_1037 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1033, value_1036)
                                _stmt_stack[-1].append(value_1037)
                                local_t2p_l209_724b6680cc_1037 = value_1037
                                _roots.scopes[-1].append(local_t2p_l209_724b6680cc_1037)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1039 = local_t2p_l208_22c452a454_1030
                                value_1040 = _Cell(value_1039)
                                _stmt_stack[-1].append(value_1040)
                                value_1041 = local_t2p_l209_724b6680cc_1037
                                value_1042 = _Cell(value_1041)
                                _stmt_stack[-1].append(value_1042)
                                value_1043 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1040, value_1042)
                                _stmt_stack[-1].append(value_1043)
                                local_t2p_l210_0f00f135c2_1043 = value_1043
                                _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_1043)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1045 = local_t2p_l210_0f00f135c2_1043
                            value_1046 = _Cell(value_1045)
                            _stmt_stack[-1].append(value_1046)
                            value_1047 = local_t2p_l208_22c452a454_1030
                            value_1048 = _Cell(value_1047)
                            _stmt_stack[-1].append(value_1048)
                            value_1049 = local_t2p_l209_724b6680cc_1037
                            value_1050 = _Cell(value_1049)
                            _stmt_stack[-1].append(value_1050)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1051 = local_t2p_l138_ca7e7b6362_10.get()
                                            _stmt_stack[-1].append(value_1051)
                                            value_1052 = _Cell(value_1051)
                                            _stmt_stack[-1].append(value_1052)
                                            value_1053 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1052)
                                            _stmt_stack[-1].append(value_1053)
                                            value_1054 = _Cell(value_1053)
                                            _stmt_stack[-1].append(value_1054)
                                            value_1055 = _Cell("children")
                                            _stmt_stack[-1].append(value_1055)
                                            value_1056 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1054, value_1055)
                                            _stmt_stack[-1].append(value_1056)
                                            local_t2p_l211_804722c2e7_1056 = value_1056
                                            _roots.scopes[-1].append(local_t2p_l211_804722c2e7_1056)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1058 = local_t2p_l211_804722c2e7_1056
                                        value_1059 = value_1058.tag
                                        value_1060 = value_1059 == 0
                                        value_1061 = value_1060
                                        if not value_1060:
                                            value_1062 = local_t2p_l211_804722c2e7_1056
                                            value_1063 = value_1062.tag
                                            value_1064 = value_1063 == 1
                                            value_1061 = value_1064
                                        if value_1061:
                                            def value_1066():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1067 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_1067)
                                                        local_t2p_l212_c44a312e45_1067 = value_1067
                                                        _roots.scopes[-1].append(local_t2p_l212_c44a312e45_1067)
                                                    value_1069 = local_t2p_l212_c44a312e45_1067
                                                    value_1070 = value_1069
                                                return value_1070
                                            value_1071 = _roots.keep(value_1066())
                                            value_1065 = value_1071
                                        else:
                                            value_1072 = local_t2p_l211_804722c2e7_1056
                                            value_1065 = value_1072
                                        value_1073 = _roots.keep(value_1065)
                                    value_1074 = _Cell(value_1073)
                                    _stmt_stack[-1].append(value_1074)
                                    value_1075 = _roots.keep(_Vector([value_1074], 1))
                                    local_t2p_l213_82c75efeee_1075 = _roots.bind(_Cell(value_1075))
                                value_1077 = _roots.keep(local_t2p_l213_82c75efeee_1075)
                                value_1078 = value_1077
                            value_1079 = _Cell(value_1078)
                            _stmt_stack[-1].append(value_1079)
                            value_1080 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1046, value_1048, value_1050, value_1079)
                            _stmt_stack[-1].append(value_1080)
                            value_1081 = value_1080
                        value_1082 = _Cell(value_1081)
                        _stmt_stack[-1].append(value_1082)
                        value_1083 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_1082)
                        _stmt_stack[-1].append(value_1083)
                        local_t2p_l214_0cab2ba1c0_1083 = _roots.bind(_Cell(value_1083))
                    _stmt_stack.append([])
                    try:
                        value_1085 = local_t2p_l214_0cab2ba1c0_1083.get()
                        _stmt_stack[-1].append(value_1085)
                        value_1086 = _Cell(value_1085)
                        _stmt_stack[-1].append(value_1086)
                        value_1087 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1087)
                        value_1088 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_1086, value_1087)
                        local_t2p_l215_d22d0faa12_1088 = value_1088
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1090 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_1092 = local_t2p_l215_d22d0faa12_1088
                                            value_1093 = value_1092 >= 0.0
                                            value_1094 = value_1093
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1094:
                                            break
                                        try:
                                            def value_1095():
                                                nonlocal local_t2p_l215_d22d0faa12_1088
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1096 = local_t2p_l214_0cab2ba1c0_1083.get()
                                                        _stmt_stack[-1].append(value_1096)
                                                        value_1097 = _Cell(value_1096)
                                                        _stmt_stack[-1].append(value_1097)
                                                        value_1098 = local_t2p_l215_d22d0faa12_1088
                                                        value_1099 = _Cell(value_1098)
                                                        _stmt_stack[-1].append(value_1099)
                                                        value_1100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_1097, value_1099)
                                                        _stmt_stack[-1].append(value_1100)
                                                        value_1101 = _Cell(value_1100)
                                                        _stmt_stack[-1].append(value_1101)
                                                        value_1102 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_1101)
                                                        _stmt_stack[-1].append(value_1102)
                                                        local_t2p_l216_8c17a7d239_1102 = _roots.bind(_Cell(value_1102))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l217_b4ca42f6f8_1103 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1105 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_1107 = local_t2p_l216_8c17a7d239_1102.get()
                                                                            _stmt_stack[-1].append(value_1107)
                                                                            value_1108 = _Cell(value_1107)
                                                                            _stmt_stack[-1].append(value_1108)
                                                                            value_1109 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_1109)
                                                                            value_1110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_1108, value_1109)
                                                                            _stmt_stack[-1].append(value_1110)
                                                                            value_1111 = _Cell(value_1110)
                                                                            _stmt_stack[-1].append(value_1111)
                                                                            value_1112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_1111)
                                                                            local_t2p_l217_b4ca42f6f8_1103.value = value_1112
                                                                    except _Thrown as value_1106:
                                                                        if value_1106.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l218_d0778f7314_1112 = _roots.bind(_Cell(value_1106.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_1114 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_1116():
                                                                                                nonlocal local_t2p_l215_d22d0faa12_1088
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1117 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_1119 = local_t2p_l216_8c17a7d239_1102.get()
                                                                                                                _stmt_stack[-1].append(value_1119)
                                                                                                                value_1120 = _Cell(value_1119)
                                                                                                                _stmt_stack[-1].append(value_1120)
                                                                                                                value_1121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_1120)
                                                                                                        except _Thrown as value_1118:
                                                                                                            if value_1118.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l219_02df5149c4_1121 = _roots.bind(_Cell(value_1118.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_1118:
                                                                                                        value_1117 = value_1118
                                                                                                    if not isinstance(value_1117, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_1117):
                                                                                                                pass
                                                                                                        except BaseException as value_1118:
                                                                                                            value_1117 = value_1118
                                                                                                    if value_1117 is not None:
                                                                                                        raise value_1117
                                                                                            value_1116()
                                                                                        except _Thrown as value_1115:
                                                                                            if value_1115.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l220_e44eb8cb0e_1122 = _roots.bind(_Cell(value_1115.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_1115:
                                                                                        value_1114 = value_1115
                                                                                    if not isinstance(value_1114, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_1114):
                                                                                                pass
                                                                                        except BaseException as value_1115:
                                                                                            value_1114 = value_1115
                                                                                    if value_1114 is not None:
                                                                                        raise value_1114
                                                                                with _roots.heap.statement_context:
                                                                                    value_1124 = local_t2p_l218_d0778f7314_1112.get()
                                                                                    _stmt_stack[-1].append(value_1124)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_1124, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_1106:
                                                                    value_1105 = value_1106
                                                                if not isinstance(value_1105, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_1105):
                                                                            pass
                                                                    except BaseException as value_1106:
                                                                        value_1105 = value_1106
                                                                if value_1105 is not None:
                                                                    raise value_1105
                                                            value_1125 = local_t2p_l217_b4ca42f6f8_1103.get()
                                                            value_1126 = _roots.keep(value_1125)
                                                        local_t2p_l221_d6c300ab65_1126 = value_1126
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l222_6f0d581dde_1127 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1129 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_1131 = local_t2p_l216_8c17a7d239_1102.get()
                                                                            _stmt_stack[-1].append(value_1131)
                                                                            value_1132 = _Cell(value_1131)
                                                                            _stmt_stack[-1].append(value_1132)
                                                                            value_1133 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_1133)
                                                                            value_1134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_1132, value_1133)
                                                                            _stmt_stack[-1].append(value_1134)
                                                                            local_t2p_l222_6f0d581dde_1127.value = value_1134
                                                                    except _Thrown as value_1130:
                                                                        if value_1130.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l223_5ab93ccfa9_1134 = _roots.bind(_Cell(value_1130.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_1136 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_1138():
                                                                                                nonlocal local_t2p_l215_d22d0faa12_1088, local_t2p_l221_d6c300ab65_1126
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1139 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_1141 = local_t2p_l216_8c17a7d239_1102.get()
                                                                                                                _stmt_stack[-1].append(value_1141)
                                                                                                                value_1142 = _Cell(value_1141)
                                                                                                                _stmt_stack[-1].append(value_1142)
                                                                                                                value_1143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_1142)
                                                                                                        except _Thrown as value_1140:
                                                                                                            if value_1140.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l224_cf6aece5de_1143 = _roots.bind(_Cell(value_1140.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_1140:
                                                                                                        value_1139 = value_1140
                                                                                                    if not isinstance(value_1139, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_1139):
                                                                                                                pass
                                                                                                        except BaseException as value_1140:
                                                                                                            value_1139 = value_1140
                                                                                                    if value_1139 is not None:
                                                                                                        raise value_1139
                                                                                            value_1138()
                                                                                        except _Thrown as value_1137:
                                                                                            if value_1137.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l225_a8efe57cb0_1144 = _roots.bind(_Cell(value_1137.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_1137:
                                                                                        value_1136 = value_1137
                                                                                    if not isinstance(value_1136, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_1136):
                                                                                                pass
                                                                                        except BaseException as value_1137:
                                                                                            value_1136 = value_1137
                                                                                    if value_1136 is not None:
                                                                                        raise value_1136
                                                                                with _roots.heap.statement_context:
                                                                                    value_1146 = local_t2p_l223_5ab93ccfa9_1134.get()
                                                                                    _stmt_stack[-1].append(value_1146)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_1146, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_1130:
                                                                    value_1129 = value_1130
                                                                if not isinstance(value_1129, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_1129):
                                                                            pass
                                                                    except BaseException as value_1130:
                                                                        value_1129 = value_1130
                                                                if value_1129 is not None:
                                                                    raise value_1129
                                                            value_1147 = local_t2p_l222_6f0d581dde_1127.get()
                                                            _stmt_stack[-1].append(value_1147)
                                                            value_1148 = value_1147
                                                        local_t2p_l226_6c9e9c148d_1148 = value_1148
                                                        _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_1148)
                                                    with _roots.heap.statement_context:
                                                        value_1150 = local_t2p_l216_8c17a7d239_1102.get()
                                                        _stmt_stack[-1].append(value_1150)
                                                        value_1151 = _Cell(value_1150)
                                                        _stmt_stack[-1].append(value_1151)
                                                        value_1152 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_1152)
                                                        value_1153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_1151, value_1152)
                                                    with _roots.heap.statement_context:
                                                        value_1154 = _Cell("childRecord")
                                                        _stmt_stack[-1].append(value_1154)
                                                        value_1155 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1155)
                                                        value_1156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1154, value_1155)
                                                        _stmt_stack[-1].append(value_1156)
                                                        local_t2p_l227_2d4d13c241_1156 = value_1156
                                                        _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_1156)
                                                    with _roots.heap.statement_context:
                                                        value_1158 = local_t2p_l227_2d4d13c241_1156
                                                        value_1159 = _Cell(value_1158)
                                                        _stmt_stack[-1].append(value_1159)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1160 = local_t2p_l132_5f21fb8a24_1.get()
                                                                local_t2p_l228_6a7fb1bc94_1160 = value_1160
                                                                _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_1160)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1162 = local_t2p_l228_6a7fb1bc94_1160
                                                                value_1163 = _Cell(value_1162)
                                                                _stmt_stack[-1].append(value_1163)
                                                                value_1164 = "record"
                                                                value_1165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1164,))
                                                                _stmt_stack[-1].append(value_1165)
                                                                value_1166 = _Cell(value_1165)
                                                                _stmt_stack[-1].append(value_1166)
                                                                value_1167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1163, value_1166)
                                                                _stmt_stack[-1].append(value_1167)
                                                                local_t2p_l229_5aaa784563_1167 = value_1167
                                                                _roots.scopes[-1].append(local_t2p_l229_5aaa784563_1167)
                                                            with _roots.heap.statement_context:
                                                                value_1169 = local_t2p_l228_6a7fb1bc94_1160
                                                                value_1170 = _Cell(value_1169)
                                                                _stmt_stack[-1].append(value_1170)
                                                                value_1171 = local_t2p_l229_5aaa784563_1167
                                                                value_1172 = _Cell(value_1171)
                                                                _stmt_stack[-1].append(value_1172)
                                                                value_1173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1170, value_1172)
                                                                _stmt_stack[-1].append(value_1173)
                                                                local_t2p_l230_8e22a7c75d_1173 = value_1173
                                                                _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_1173)
                                                            value_1175 = local_t2p_l230_8e22a7c75d_1173
                                                            value_1176 = _Cell(value_1175)
                                                            _stmt_stack[-1].append(value_1176)
                                                            value_1177 = local_t2p_l228_6a7fb1bc94_1160
                                                            value_1178 = _Cell(value_1177)
                                                            _stmt_stack[-1].append(value_1178)
                                                            value_1179 = local_t2p_l229_5aaa784563_1167
                                                            value_1180 = _Cell(value_1179)
                                                            _stmt_stack[-1].append(value_1180)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1181 = local_t2p_l221_d6c300ab65_1126
                                                                    value_1182 = value_1181
                                                                    value_1183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1182,))
                                                                    value_1184 = _Cell(value_1183)
                                                                    value_1185 = _Vector([value_1184], 1)
                                                                    local_t2p_l231_a364d5672e_1185 = _roots.bind(_Cell(value_1185))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1187 = _roots.keep(local_t2p_l231_a364d5672e_1185)
                                                                value_1188 = value_1187
                                                            value_1189 = _Cell(value_1188)
                                                            _stmt_stack[-1].append(value_1189)
                                                            value_1190 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1176, value_1178, value_1180, value_1189)
                                                            _stmt_stack[-1].append(value_1190)
                                                            value_1191 = value_1190
                                                        value_1192 = _Cell(value_1191)
                                                        _stmt_stack[-1].append(value_1192)
                                                        value_1193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1159, value_1192)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1194 = local_t2p_l227_2d4d13c241_1156
                                                                value_1195 = _Cell(value_1194)
                                                                _stmt_stack[-1].append(value_1195)
                                                                value_1196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1195)
                                                                _stmt_stack[-1].append(value_1196)
                                                                local_t2p_l232_30d45adcf1_1196 = value_1196
                                                                _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_1196)
                                                            try:
                                                                value_1198 = "spec"
                                                                value_1199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1198,))
                                                                local_t2p_l233_e0ea624ee3_1199 = value_1199
                                                                _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_1199)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1201 = local_t2p_l226_6c9e9c148d_1148
                                                                    local_t2p_l234_99f8724dff_1201 = value_1201
                                                                    _roots.scopes[-1].append(local_t2p_l234_99f8724dff_1201)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_1203 = local_t2p_l232_30d45adcf1_1196
                                                                    value_1204 = _Cell(value_1203)
                                                                    _stmt_stack[-1].append(value_1204)
                                                                    value_1205 = local_t2p_l233_e0ea624ee3_1199
                                                                    value_1206 = _Cell(value_1205)
                                                                    _stmt_stack[-1].append(value_1206)
                                                                    value_1207 = local_t2p_l234_99f8724dff_1201
                                                                    value_1208 = _Cell(value_1207)
                                                                    _stmt_stack[-1].append(value_1208)
                                                                    value_1209 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1209)
                                                                    value_1210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_1204, value_1206, value_1208, value_1209)
                                                                value_1211 = local_t2p_l234_99f8724dff_1201
                                                                value_1212 = value_1211
                                                            value_1213 = _roots.keep(value_1212)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1214 = local_t2p_l227_2d4d13c241_1156
                                                                value_1215 = _Cell(value_1214)
                                                                _stmt_stack[-1].append(value_1215)
                                                                value_1216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1215)
                                                                _stmt_stack[-1].append(value_1216)
                                                                local_t2p_l235_26c22d455c_1216 = value_1216
                                                                _roots.scopes[-1].append(local_t2p_l235_26c22d455c_1216)
                                                            try:
                                                                value_1218 = "declaredBy"
                                                                value_1219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1218,))
                                                                local_t2p_l236_fe30b3e5b5_1219 = value_1219
                                                                _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_1219)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1221 = local_t2p_l138_ca7e7b6362_10.get()
                                                                    _stmt_stack[-1].append(value_1221)
                                                                    value_1222 = _Cell(value_1221)
                                                                    _stmt_stack[-1].append(value_1222)
                                                                    value_1223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1222)
                                                                    _stmt_stack[-1].append(value_1223)
                                                                    value_1224 = _Cell(value_1223)
                                                                    _stmt_stack[-1].append(value_1224)
                                                                    value_1225 = _Cell("name")
                                                                    _stmt_stack[-1].append(value_1225)
                                                                    value_1226 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1224, value_1225)
                                                                    _stmt_stack[-1].append(value_1226)
                                                                    value_1227 = _Cell(value_1226)
                                                                    _stmt_stack[-1].append(value_1227)
                                                                    value_1228 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_1227)
                                                                    value_1229 = "factory \"" + value_1228
                                                                    value_1230 = local_t2p_l138_ca7e7b6362_10.get()
                                                                    _stmt_stack[-1].append(value_1230)
                                                                    value_1231 = _Cell(value_1230)
                                                                    _stmt_stack[-1].append(value_1231)
                                                                    value_1232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1231)
                                                                    _stmt_stack[-1].append(value_1232)
                                                                    value_1233 = _Cell(value_1232)
                                                                    _stmt_stack[-1].append(value_1233)
                                                                    value_1234 = _Cell("registrant")
                                                                    _stmt_stack[-1].append(value_1234)
                                                                    value_1235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1233, value_1234)
                                                                    _stmt_stack[-1].append(value_1235)
                                                                    value_1236 = _Cell(value_1235)
                                                                    _stmt_stack[-1].append(value_1236)
                                                                    value_1237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1236)
                                                                    if value_1237:
                                                                        value_1239 = local_t2p_l138_ca7e7b6362_10.get()
                                                                        _stmt_stack[-1].append(value_1239)
                                                                        value_1240 = _Cell(value_1239)
                                                                        _stmt_stack[-1].append(value_1240)
                                                                        value_1241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1240)
                                                                        _stmt_stack[-1].append(value_1241)
                                                                        value_1242 = _Cell(value_1241)
                                                                        _stmt_stack[-1].append(value_1242)
                                                                        value_1243 = _Cell("registrant")
                                                                        _stmt_stack[-1].append(value_1243)
                                                                        value_1244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1242, value_1243)
                                                                        _stmt_stack[-1].append(value_1244)
                                                                        value_1245 = _Cell(value_1244)
                                                                        _stmt_stack[-1].append(value_1245)
                                                                        value_1246 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_1245)
                                                                        value_1247 = value_1246 + ")"
                                                                        value_1248 = " (" + value_1247
                                                                        value_1238 = value_1248
                                                                    else:
                                                                        value_1238 = ""
                                                                    value_1249 = value_1238 + ""
                                                                    value_1250 = "\"" + value_1249
                                                                    value_1251 = value_1229 + value_1250
                                                                    value_1252 = value_1251
                                                                    value_1253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1252,))
                                                                    _stmt_stack[-1].append(value_1253)
                                                                    local_t2p_l237_c486ecb3d7_1253 = value_1253
                                                                    _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_1253)
                                                                with _roots.heap.statement_context:
                                                                    value_1255 = local_t2p_l235_26c22d455c_1216
                                                                    value_1256 = _Cell(value_1255)
                                                                    _stmt_stack[-1].append(value_1256)
                                                                    value_1257 = local_t2p_l236_fe30b3e5b5_1219
                                                                    value_1258 = _Cell(value_1257)
                                                                    _stmt_stack[-1].append(value_1258)
                                                                    value_1259 = local_t2p_l237_c486ecb3d7_1253
                                                                    value_1260 = _Cell(value_1259)
                                                                    _stmt_stack[-1].append(value_1260)
                                                                    value_1261 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1261)
                                                                    value_1262 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_1256, value_1258, value_1260, value_1261)
                                                                value_1263 = local_t2p_l237_c486ecb3d7_1253
                                                                value_1264 = value_1263
                                                            value_1265 = _roots.keep(value_1264)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1266 = local_t2p_l227_2d4d13c241_1156
                                                                value_1267 = _Cell(value_1266)
                                                                _stmt_stack[-1].append(value_1267)
                                                                value_1268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1267)
                                                                _stmt_stack[-1].append(value_1268)
                                                                local_t2p_l238_82cc8a8f4f_1268 = value_1268
                                                                _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_1268)
                                                            try:
                                                                value_1270 = "parent"
                                                                value_1271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1270,))
                                                                local_t2p_l239_4a1fc9c484_1271 = value_1271
                                                                _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_1271)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1273 = local_t2p_l138_ca7e7b6362_10.get()
                                                                    _stmt_stack[-1].append(value_1273)
                                                                    value_1274 = _Cell(value_1273)
                                                                    _stmt_stack[-1].append(value_1274)
                                                                    value_1275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1274)
                                                                    _stmt_stack[-1].append(value_1275)
                                                                    value_1276 = _Cell(value_1275)
                                                                    _stmt_stack[-1].append(value_1276)
                                                                    value_1277 = _Cell("name")
                                                                    _stmt_stack[-1].append(value_1277)
                                                                    value_1278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1276, value_1277)
                                                                    _stmt_stack[-1].append(value_1278)
                                                                    value_1279 = _Cell(value_1278)
                                                                    _stmt_stack[-1].append(value_1279)
                                                                    value_1280 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_1279)
                                                                    value_1281 = value_1280 + ""
                                                                    value_1282 = "factory:" + value_1281
                                                                    value_1283 = value_1282
                                                                    value_1284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1283,))
                                                                    _stmt_stack[-1].append(value_1284)
                                                                    local_t2p_l240_b2de68daa3_1284 = value_1284
                                                                    _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_1284)
                                                                with _roots.heap.statement_context:
                                                                    value_1286 = local_t2p_l238_82cc8a8f4f_1268
                                                                    value_1287 = _Cell(value_1286)
                                                                    _stmt_stack[-1].append(value_1287)
                                                                    value_1288 = local_t2p_l239_4a1fc9c484_1271
                                                                    value_1289 = _Cell(value_1288)
                                                                    _stmt_stack[-1].append(value_1289)
                                                                    value_1290 = local_t2p_l240_b2de68daa3_1284
                                                                    value_1291 = _Cell(value_1290)
                                                                    _stmt_stack[-1].append(value_1291)
                                                                    value_1292 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1292)
                                                                    value_1293 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_1287, value_1289, value_1291, value_1292)
                                                                value_1294 = local_t2p_l240_b2de68daa3_1284
                                                                value_1295 = value_1294
                                                            value_1296 = _roots.keep(value_1295)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1297 = local_t2p_l227_2d4d13c241_1156
                                                                value_1298 = _Cell(value_1297)
                                                                _stmt_stack[-1].append(value_1298)
                                                                value_1299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1298)
                                                                _stmt_stack[-1].append(value_1299)
                                                                local_t2p_l241_ea025e53d8_1299 = value_1299
                                                                _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_1299)
                                                            try:
                                                                value_1301 = "declarationEpoch"
                                                                value_1302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1301,))
                                                                local_t2p_l242_b6edf2537f_1302 = value_1302
                                                                _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_1302)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1304 = local_t2p_l241_ea025e53d8_1299
                                                                    value_1305 = _Cell(value_1304)
                                                                    _stmt_stack[-1].append(value_1305)
                                                                    value_1306 = local_t2p_l242_b6edf2537f_1302
                                                                    value_1307 = _Cell(value_1306)
                                                                    _stmt_stack[-1].append(value_1307)
                                                                    value_1308 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_1305, value_1307)
                                                                    _stmt_stack[-1].append(value_1308)
                                                                    local_t2p_l243_ca8ea9adc4_1308 = value_1308
                                                                    _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_1308)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1310 = local_t2p_l243_ca8ea9adc4_1308
                                                                        value_1311 = _Cell(value_1310)
                                                                        _stmt_stack[-1].append(value_1311)
                                                                        value_1312 = 1.0
                                                                        value_1313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1312,))
                                                                        _stmt_stack[-1].append(value_1313)
                                                                        value_1314 = _Cell(value_1313)
                                                                        _stmt_stack[-1].append(value_1314)
                                                                        value_1315 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_1311, value_1314)
                                                                        _stmt_stack[-1].append(value_1315)
                                                                        local_t2p_l244_a1c0e986e2_1315 = value_1315
                                                                        _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_1315)
                                                                    with _roots.heap.statement_context:
                                                                        value_1317 = local_t2p_l241_ea025e53d8_1299
                                                                        value_1318 = _Cell(value_1317)
                                                                        _stmt_stack[-1].append(value_1318)
                                                                        value_1319 = local_t2p_l242_b6edf2537f_1302
                                                                        value_1320 = _Cell(value_1319)
                                                                        _stmt_stack[-1].append(value_1320)
                                                                        value_1321 = local_t2p_l244_a1c0e986e2_1315
                                                                        value_1322 = _Cell(value_1321)
                                                                        _stmt_stack[-1].append(value_1322)
                                                                        value_1323 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1323)
                                                                        value_1324 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_1318, value_1320, value_1322, value_1323)
                                                                    value_1325 = local_t2p_l244_a1c0e986e2_1315
                                                                    value_1326 = value_1325
                                                                value_1327 = _roots.keep(value_1326)
                                                            value_1328 = _roots.keep(value_1327)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1329 = local_t2p_l141_870182163f_22.get()
                                                                _stmt_stack[-1].append(value_1329)
                                                                value_1330 = _Cell(value_1329)
                                                                _stmt_stack[-1].append(value_1330)
                                                                value_1331 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1330)
                                                                _stmt_stack[-1].append(value_1331)
                                                                local_t2p_l245_2dbae27358_1331 = value_1331
                                                                _roots.scopes[-1].append(local_t2p_l245_2dbae27358_1331)
                                                            with _roots.heap.statement_context:
                                                                value_1333 = local_t2p_l245_2dbae27358_1331
                                                                value_1334 = _Cell(value_1333)
                                                                _stmt_stack[-1].append(value_1334)
                                                                value_1335 = "push"
                                                                value_1336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1335,))
                                                                _stmt_stack[-1].append(value_1336)
                                                                value_1337 = _Cell(value_1336)
                                                                _stmt_stack[-1].append(value_1337)
                                                                value_1338 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1334, value_1337)
                                                                _stmt_stack[-1].append(value_1338)
                                                                local_t2p_l246_0cb76d6b74_1338 = value_1338
                                                                _roots.scopes[-1].append(local_t2p_l246_0cb76d6b74_1338)
                                                            with _roots.heap.statement_context:
                                                                value_1340 = local_t2p_l245_2dbae27358_1331
                                                                value_1341 = _Cell(value_1340)
                                                                _stmt_stack[-1].append(value_1341)
                                                                value_1342 = local_t2p_l246_0cb76d6b74_1338
                                                                value_1343 = _Cell(value_1342)
                                                                _stmt_stack[-1].append(value_1343)
                                                                value_1344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1341, value_1343)
                                                                _stmt_stack[-1].append(value_1344)
                                                                local_t2p_l247_8ba40fafca_1344 = value_1344
                                                                _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_1344)
                                                            value_1346 = local_t2p_l247_8ba40fafca_1344
                                                            value_1347 = _Cell(value_1346)
                                                            _stmt_stack[-1].append(value_1347)
                                                            value_1348 = local_t2p_l245_2dbae27358_1331
                                                            value_1349 = _Cell(value_1348)
                                                            _stmt_stack[-1].append(value_1349)
                                                            value_1350 = local_t2p_l246_0cb76d6b74_1338
                                                            value_1351 = _Cell(value_1350)
                                                            _stmt_stack[-1].append(value_1351)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1352 = local_t2p_l221_d6c300ab65_1126
                                                                            value_1353 = value_1352
                                                                            value_1354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1353,))
                                                                            _stmt_stack[-1].append(value_1354)
                                                                            value_1355 = _Cell(value_1354)
                                                                            _stmt_stack[-1].append(value_1355)
                                                                            value_1356 = local_t2p_l227_2d4d13c241_1156
                                                                            value_1357 = _Cell(value_1356)
                                                                            _stmt_stack[-1].append(value_1357)
                                                                            value_1358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1357)
                                                                            _stmt_stack[-1].append(value_1358)
                                                                            value_1359 = _Cell(value_1358)
                                                                            _stmt_stack[-1].append(value_1359)
                                                                            value_1360 = _roots.keep(_Vector([value_1355, value_1359], 2))
                                                                            local_t2p_l248_babe08786a_1360 = _roots.bind(_Cell(value_1360))
                                                                        value_1362 = _roots.keep(local_t2p_l248_babe08786a_1360)
                                                                        value_1363 = value_1362
                                                                    value_1364 = _Cell(value_1363)
                                                                    _stmt_stack[-1].append(value_1364)
                                                                    value_1365 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_1364)
                                                                    _stmt_stack[-1].append(value_1365)
                                                                    value_1366 = _Cell(value_1365)
                                                                    _stmt_stack[-1].append(value_1366)
                                                                    value_1367 = _roots.keep(_Vector([value_1366], 1))
                                                                    local_t2p_l249_fdaedc4341_1367 = _roots.bind(_Cell(value_1367))
                                                                value_1369 = _roots.keep(local_t2p_l249_fdaedc4341_1367)
                                                                value_1370 = value_1369
                                                            value_1371 = _Cell(value_1370)
                                                            _stmt_stack[-1].append(value_1371)
                                                            value_1372 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1347, value_1349, value_1351, value_1371)
                                                            _stmt_stack[-1].append(value_1372)
                                                            value_1373 = value_1372
                                            value_1095()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1374():
                                                nonlocal local_t2p_l215_d22d0faa12_1088
                                                _stmt_stack.append([])
                                                try:
                                                    value_1375 = local_t2p_l214_0cab2ba1c0_1083.get()
                                                    _stmt_stack[-1].append(value_1375)
                                                    value_1376 = _Cell(value_1375)
                                                    _stmt_stack[-1].append(value_1376)
                                                    value_1377 = local_t2p_l215_d22d0faa12_1088
                                                    value_1378 = value_1377 + 1.0
                                                    value_1379 = _Cell(value_1378)
                                                    _stmt_stack[-1].append(value_1379)
                                                    value_1380 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_1376, value_1379)
                                                    local_t2p_l215_d22d0faa12_1088 = value_1380
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1374()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_1091:
                                if value_1091.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l250_56655f14ae_1380 = _roots.bind(_Cell(value_1091.value))
                                        with _roots.heap.statement_context:
                                            value_1382 = None
                                            try:
                                                try:
                                                    def value_1384():
                                                        nonlocal local_t2p_l215_d22d0faa12_1088
                                                        with _roots.heap.statement_context:
                                                            value_1385 = local_t2p_l214_0cab2ba1c0_1083.get()
                                                            _stmt_stack[-1].append(value_1385)
                                                            value_1386 = _Cell(value_1385)
                                                            _stmt_stack[-1].append(value_1386)
                                                            value_1387 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1386)
                                                    value_1384()
                                                except _Thrown as value_1383:
                                                    if value_1383.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l251_ee109d0e5e_1387 = _roots.bind(_Cell(value_1383.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1383:
                                                value_1382 = value_1383
                                            if not isinstance(value_1382, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1382):
                                                        pass
                                                except BaseException as value_1383:
                                                    value_1382 = value_1383
                                            if value_1382 is not None:
                                                raise value_1382
                                        _stmt_stack.append([])
                                        try:
                                            value_1389 = local_t2p_l250_56655f14ae_1380.get()
                                            _stmt_stack[-1].append(value_1389)
                                            raise _Thrown("_exception_1aae260824799b", value_1389, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_1091:
                            value_1090 = value_1091
                        if not isinstance(value_1090, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1090):
                                    _stmt_stack.append([])
                                    try:
                                        value_1390 = local_t2p_l214_0cab2ba1c0_1083.get()
                                        _stmt_stack[-1].append(value_1390)
                                        value_1391 = _Cell(value_1390)
                                        _stmt_stack[-1].append(value_1391)
                                        value_1392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1391)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_1091:
                                value_1090 = value_1091
                        if value_1090 is not None:
                            raise value_1090
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1393 = local_t2p_l141_870182163f_22.get()
                        _stmt_stack[-1].append(value_1393)
                        value_1394 = _Cell(value_1393)
                        _stmt_stack[-1].append(value_1394)
                        value_1395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1394)
                        _stmt_stack[-1].append(value_1395)
                        value_1396 = _Cell(value_1395)
                        _stmt_stack[-1].append(value_1396)
                        value_1397 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_1396)
                        _stmt_stack[-1].append(value_1397)
                        local_t2p_l252_8ef0626be3_1397 = _roots.bind(_Cell(value_1397))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1399 = local_t2p_l252_8ef0626be3_1397.get()
                        _stmt_stack[-1].append(value_1399)
                        value_1400 = _Cell(value_1399)
                        _stmt_stack[-1].append(value_1400)
                        value_1401 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1401)
                        value_1402 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_1400, value_1401)
                        local_t2p_l253_976a7ba71d_1402 = value_1402
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1404 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_1406 = local_t2p_l253_976a7ba71d_1402
                                            value_1407 = value_1406 >= 0.0
                                            value_1408 = value_1407
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1408:
                                            break
                                        try:
                                            def value_1409():
                                                nonlocal local_t2p_l253_976a7ba71d_1402
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1410 = local_t2p_l252_8ef0626be3_1397.get()
                                                        _stmt_stack[-1].append(value_1410)
                                                        value_1411 = _Cell(value_1410)
                                                        _stmt_stack[-1].append(value_1411)
                                                        value_1412 = local_t2p_l253_976a7ba71d_1402
                                                        value_1413 = _Cell(value_1412)
                                                        _stmt_stack[-1].append(value_1413)
                                                        value_1414 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_1411, value_1413)
                                                        _stmt_stack[-1].append(value_1414)
                                                        value_1415 = _Cell(value_1414)
                                                        _stmt_stack[-1].append(value_1415)
                                                        value_1416 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_1415)
                                                        _stmt_stack[-1].append(value_1416)
                                                        local_t2p_l254_9eb1c5a67d_1416 = _roots.bind(_Cell(value_1416))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l255_f3b5395029_1417 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1419 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_1421 = local_t2p_l254_9eb1c5a67d_1416.get()
                                                                            _stmt_stack[-1].append(value_1421)
                                                                            value_1422 = _Cell(value_1421)
                                                                            _stmt_stack[-1].append(value_1422)
                                                                            value_1423 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_1423)
                                                                            value_1424 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_1422, value_1423)
                                                                            _stmt_stack[-1].append(value_1424)
                                                                            local_t2p_l255_f3b5395029_1417.value = value_1424
                                                                    except _Thrown as value_1420:
                                                                        if value_1420.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l256_f6bd75e590_1424 = _roots.bind(_Cell(value_1420.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_1426 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_1428():
                                                                                                nonlocal local_t2p_l253_976a7ba71d_1402
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1429 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_1431 = local_t2p_l254_9eb1c5a67d_1416.get()
                                                                                                                _stmt_stack[-1].append(value_1431)
                                                                                                                value_1432 = _Cell(value_1431)
                                                                                                                _stmt_stack[-1].append(value_1432)
                                                                                                                value_1433 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_1432)
                                                                                                        except _Thrown as value_1430:
                                                                                                            if value_1430.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l257_5f50f1db47_1433 = _roots.bind(_Cell(value_1430.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_1430:
                                                                                                        value_1429 = value_1430
                                                                                                    if not isinstance(value_1429, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_1429):
                                                                                                                pass
                                                                                                        except BaseException as value_1430:
                                                                                                            value_1429 = value_1430
                                                                                                    if value_1429 is not None:
                                                                                                        raise value_1429
                                                                                            value_1428()
                                                                                        except _Thrown as value_1427:
                                                                                            if value_1427.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l258_e93f55970c_1434 = _roots.bind(_Cell(value_1427.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_1427:
                                                                                        value_1426 = value_1427
                                                                                    if not isinstance(value_1426, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_1426):
                                                                                                pass
                                                                                        except BaseException as value_1427:
                                                                                            value_1426 = value_1427
                                                                                    if value_1426 is not None:
                                                                                        raise value_1426
                                                                                with _roots.heap.statement_context:
                                                                                    value_1436 = local_t2p_l256_f6bd75e590_1424.get()
                                                                                    _stmt_stack[-1].append(value_1436)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_1436, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_1420:
                                                                    value_1419 = value_1420
                                                                if not isinstance(value_1419, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_1419):
                                                                            pass
                                                                    except BaseException as value_1420:
                                                                        value_1419 = value_1420
                                                                if value_1419 is not None:
                                                                    raise value_1419
                                                            value_1437 = local_t2p_l255_f3b5395029_1417.get()
                                                            _stmt_stack[-1].append(value_1437)
                                                            value_1438 = value_1437
                                                        local_t2p_l259_a965fa378c_1438 = value_1438
                                                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_1438)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l260_14554628c3_1439 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1441 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_1443 = local_t2p_l254_9eb1c5a67d_1416.get()
                                                                            _stmt_stack[-1].append(value_1443)
                                                                            value_1444 = _Cell(value_1443)
                                                                            _stmt_stack[-1].append(value_1444)
                                                                            value_1445 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_1445)
                                                                            value_1446 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_1444, value_1445)
                                                                            _stmt_stack[-1].append(value_1446)
                                                                            local_t2p_l260_14554628c3_1439.value = value_1446
                                                                    except _Thrown as value_1442:
                                                                        if value_1442.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l261_2cf8e99793_1446 = _roots.bind(_Cell(value_1442.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_1448 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_1450():
                                                                                                nonlocal local_t2p_l253_976a7ba71d_1402
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1451 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_1453 = local_t2p_l254_9eb1c5a67d_1416.get()
                                                                                                                _stmt_stack[-1].append(value_1453)
                                                                                                                value_1454 = _Cell(value_1453)
                                                                                                                _stmt_stack[-1].append(value_1454)
                                                                                                                value_1455 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_1454)
                                                                                                        except _Thrown as value_1452:
                                                                                                            if value_1452.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l262_1a84a42345_1455 = _roots.bind(_Cell(value_1452.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_1452:
                                                                                                        value_1451 = value_1452
                                                                                                    if not isinstance(value_1451, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_1451):
                                                                                                                pass
                                                                                                        except BaseException as value_1452:
                                                                                                            value_1451 = value_1452
                                                                                                    if value_1451 is not None:
                                                                                                        raise value_1451
                                                                                            value_1450()
                                                                                        except _Thrown as value_1449:
                                                                                            if value_1449.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l263_8a9df07565_1456 = _roots.bind(_Cell(value_1449.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_1449:
                                                                                        value_1448 = value_1449
                                                                                    if not isinstance(value_1448, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_1448):
                                                                                                pass
                                                                                        except BaseException as value_1449:
                                                                                            value_1448 = value_1449
                                                                                    if value_1448 is not None:
                                                                                        raise value_1448
                                                                                with _roots.heap.statement_context:
                                                                                    value_1458 = local_t2p_l261_2cf8e99793_1446.get()
                                                                                    _stmt_stack[-1].append(value_1458)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_1458, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_1442:
                                                                    value_1441 = value_1442
                                                                if not isinstance(value_1441, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_1441):
                                                                            pass
                                                                    except BaseException as value_1442:
                                                                        value_1441 = value_1442
                                                                if value_1441 is not None:
                                                                    raise value_1441
                                                            value_1459 = local_t2p_l260_14554628c3_1439.get()
                                                            _stmt_stack[-1].append(value_1459)
                                                            value_1460 = value_1459
                                                        local_t2p_l264_f5e4a8caf5_1460 = value_1460
                                                        _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_1460)
                                                    with _roots.heap.statement_context:
                                                        value_1462 = local_t2p_l254_9eb1c5a67d_1416.get()
                                                        _stmt_stack[-1].append(value_1462)
                                                        value_1463 = _Cell(value_1462)
                                                        _stmt_stack[-1].append(value_1463)
                                                        value_1464 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_1464)
                                                        value_1465 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_1463, value_1464)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1466 = local_t2p_l132_5f21fb8a24_1.get()
                                                                local_t2p_l265_b22032509d_1466 = value_1466
                                                                _roots.scopes[-1].append(local_t2p_l265_b22032509d_1466)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1468 = local_t2p_l265_b22032509d_1466
                                                                value_1469 = _Cell(value_1468)
                                                                _stmt_stack[-1].append(value_1469)
                                                                value_1470 = "markDirty"
                                                                value_1471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1470,))
                                                                _stmt_stack[-1].append(value_1471)
                                                                value_1472 = _Cell(value_1471)
                                                                _stmt_stack[-1].append(value_1472)
                                                                value_1473 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1469, value_1472)
                                                                _stmt_stack[-1].append(value_1473)
                                                                local_t2p_l266_fee92970db_1473 = value_1473
                                                                _roots.scopes[-1].append(local_t2p_l266_fee92970db_1473)
                                                            with _roots.heap.statement_context:
                                                                value_1475 = local_t2p_l265_b22032509d_1466
                                                                value_1476 = _Cell(value_1475)
                                                                _stmt_stack[-1].append(value_1476)
                                                                value_1477 = local_t2p_l266_fee92970db_1473
                                                                value_1478 = _Cell(value_1477)
                                                                _stmt_stack[-1].append(value_1478)
                                                                value_1479 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1476, value_1478)
                                                                _stmt_stack[-1].append(value_1479)
                                                                local_t2p_l267_652bd99482_1479 = value_1479
                                                                _roots.scopes[-1].append(local_t2p_l267_652bd99482_1479)
                                                            value_1481 = local_t2p_l267_652bd99482_1479
                                                            value_1482 = _Cell(value_1481)
                                                            _stmt_stack[-1].append(value_1482)
                                                            value_1483 = local_t2p_l265_b22032509d_1466
                                                            value_1484 = _Cell(value_1483)
                                                            _stmt_stack[-1].append(value_1484)
                                                            value_1485 = local_t2p_l266_fee92970db_1473
                                                            value_1486 = _Cell(value_1485)
                                                            _stmt_stack[-1].append(value_1486)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1487 = local_t2p_l259_a965fa378c_1438
                                                                    value_1488 = _Cell(value_1487)
                                                                    value_1489 = local_t2p_l264_f5e4a8caf5_1460
                                                                    value_1490 = _Cell(value_1489)
                                                                    value_1491 = _Vector([value_1488, value_1490], 2)
                                                                    local_t2p_l268_7121389634_1491 = _roots.bind(_Cell(value_1491))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1493 = _roots.keep(local_t2p_l268_7121389634_1491)
                                                                value_1494 = value_1493
                                                            value_1495 = _Cell(value_1494)
                                                            _stmt_stack[-1].append(value_1495)
                                                            value_1496 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1482, value_1484, value_1486, value_1495)
                                                            _stmt_stack[-1].append(value_1496)
                                                            value_1497 = value_1496
                                            value_1409()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1498():
                                                nonlocal local_t2p_l253_976a7ba71d_1402
                                                _stmt_stack.append([])
                                                try:
                                                    value_1499 = local_t2p_l252_8ef0626be3_1397.get()
                                                    _stmt_stack[-1].append(value_1499)
                                                    value_1500 = _Cell(value_1499)
                                                    _stmt_stack[-1].append(value_1500)
                                                    value_1501 = local_t2p_l253_976a7ba71d_1402
                                                    value_1502 = value_1501 + 1.0
                                                    value_1503 = _Cell(value_1502)
                                                    _stmt_stack[-1].append(value_1503)
                                                    value_1504 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_1500, value_1503)
                                                    local_t2p_l253_976a7ba71d_1402 = value_1504
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1498()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_1405:
                                if value_1405.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l269_2fffba3d24_1504 = _roots.bind(_Cell(value_1405.value))
                                        with _roots.heap.statement_context:
                                            value_1506 = None
                                            try:
                                                try:
                                                    def value_1508():
                                                        nonlocal local_t2p_l253_976a7ba71d_1402
                                                        with _roots.heap.statement_context:
                                                            value_1509 = local_t2p_l252_8ef0626be3_1397.get()
                                                            _stmt_stack[-1].append(value_1509)
                                                            value_1510 = _Cell(value_1509)
                                                            _stmt_stack[-1].append(value_1510)
                                                            value_1511 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1510)
                                                    value_1508()
                                                except _Thrown as value_1507:
                                                    if value_1507.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l270_e75ef8568a_1511 = _roots.bind(_Cell(value_1507.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1507:
                                                value_1506 = value_1507
                                            if not isinstance(value_1506, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1506):
                                                        pass
                                                except BaseException as value_1507:
                                                    value_1506 = value_1507
                                            if value_1506 is not None:
                                                raise value_1506
                                        _stmt_stack.append([])
                                        try:
                                            value_1513 = local_t2p_l269_2fffba3d24_1504.get()
                                            _stmt_stack[-1].append(value_1513)
                                            raise _Thrown("_exception_1aae260824799b", value_1513, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_1405:
                            value_1404 = value_1405
                        if not isinstance(value_1404, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1404):
                                    _stmt_stack.append([])
                                    try:
                                        value_1514 = local_t2p_l252_8ef0626be3_1397.get()
                                        _stmt_stack[-1].append(value_1514)
                                        value_1515 = _Cell(value_1514)
                                        _stmt_stack[-1].append(value_1515)
                                        value_1516 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1515)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_1405:
                                value_1404 = value_1405
                        if value_1404 is not None:
                            raise value_1404
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1517 = local_t2p_l141_870182163f_22.get()
                        _stmt_stack[-1].append(value_1517)
                        value_1518 = _Cell(value_1517)
                        _stmt_stack[-1].append(value_1518)
                        value_1519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1518)
                        _stmt_stack[-1].append(value_1519)
                        value_1520 = _Cell(value_1519)
                        _stmt_stack[-1].append(value_1520)
                        value_1521 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_1520)
                        _stmt_stack[-1].append(value_1521)
                        local_t2p_l271_bf8de92c10_1521 = _roots.bind(_Cell(value_1521))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1523 = local_t2p_l271_bf8de92c10_1521.get()
                        _stmt_stack[-1].append(value_1523)
                        value_1524 = _Cell(value_1523)
                        _stmt_stack[-1].append(value_1524)
                        value_1525 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1525)
                        value_1526 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_1524, value_1525)
                        local_t2p_l272_de3e04135b_1526 = value_1526
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1528 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_1530 = local_t2p_l272_de3e04135b_1526
                                            value_1531 = value_1530 >= 0.0
                                            value_1532 = value_1531
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1532:
                                            break
                                        try:
                                            def value_1533():
                                                nonlocal local_t2p_l272_de3e04135b_1526
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1534 = local_t2p_l271_bf8de92c10_1521.get()
                                                        _stmt_stack[-1].append(value_1534)
                                                        value_1535 = _Cell(value_1534)
                                                        _stmt_stack[-1].append(value_1535)
                                                        value_1536 = local_t2p_l272_de3e04135b_1526
                                                        value_1537 = _Cell(value_1536)
                                                        _stmt_stack[-1].append(value_1537)
                                                        value_1538 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_1535, value_1537)
                                                        _stmt_stack[-1].append(value_1538)
                                                        value_1539 = _Cell(value_1538)
                                                        _stmt_stack[-1].append(value_1539)
                                                        value_1540 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_1539)
                                                        _stmt_stack[-1].append(value_1540)
                                                        local_t2p_l273_599ca134c8_1540 = _roots.bind(_Cell(value_1540))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l274_814c01004e_1541 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1543 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_1545 = local_t2p_l273_599ca134c8_1540.get()
                                                                            _stmt_stack[-1].append(value_1545)
                                                                            value_1546 = _Cell(value_1545)
                                                                            _stmt_stack[-1].append(value_1546)
                                                                            value_1547 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_1547)
                                                                            value_1548 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_1546, value_1547)
                                                                            _stmt_stack[-1].append(value_1548)
                                                                            local_t2p_l274_814c01004e_1541.value = value_1548
                                                                    except _Thrown as value_1544:
                                                                        if value_1544.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l275_13f950b6f8_1548 = _roots.bind(_Cell(value_1544.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_1550 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_1552():
                                                                                                nonlocal local_t2p_l272_de3e04135b_1526
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1553 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_1555 = local_t2p_l273_599ca134c8_1540.get()
                                                                                                                _stmt_stack[-1].append(value_1555)
                                                                                                                value_1556 = _Cell(value_1555)
                                                                                                                _stmt_stack[-1].append(value_1556)
                                                                                                                value_1557 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_1556)
                                                                                                        except _Thrown as value_1554:
                                                                                                            if value_1554.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l276_55f02fefb6_1557 = _roots.bind(_Cell(value_1554.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_1554:
                                                                                                        value_1553 = value_1554
                                                                                                    if not isinstance(value_1553, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_1553):
                                                                                                                pass
                                                                                                        except BaseException as value_1554:
                                                                                                            value_1553 = value_1554
                                                                                                    if value_1553 is not None:
                                                                                                        raise value_1553
                                                                                            value_1552()
                                                                                        except _Thrown as value_1551:
                                                                                            if value_1551.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l277_0aa4415d08_1558 = _roots.bind(_Cell(value_1551.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_1551:
                                                                                        value_1550 = value_1551
                                                                                    if not isinstance(value_1550, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_1550):
                                                                                                pass
                                                                                        except BaseException as value_1551:
                                                                                            value_1550 = value_1551
                                                                                    if value_1550 is not None:
                                                                                        raise value_1550
                                                                                with _roots.heap.statement_context:
                                                                                    value_1560 = local_t2p_l275_13f950b6f8_1548.get()
                                                                                    _stmt_stack[-1].append(value_1560)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_1560, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_1544:
                                                                    value_1543 = value_1544
                                                                if not isinstance(value_1543, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_1543):
                                                                            pass
                                                                    except BaseException as value_1544:
                                                                        value_1543 = value_1544
                                                                if value_1543 is not None:
                                                                    raise value_1543
                                                            value_1561 = local_t2p_l274_814c01004e_1541.get()
                                                            _stmt_stack[-1].append(value_1561)
                                                            value_1562 = value_1561
                                                        local_t2p_l278_ed361bf816_1562 = value_1562
                                                        _roots.scopes[-1].append(local_t2p_l278_ed361bf816_1562)
                                                    with _roots.heap.statement_context:
                                                        value_1564 = local_t2p_l273_599ca134c8_1540.get()
                                                        _stmt_stack[-1].append(value_1564)
                                                        value_1565 = _Cell(value_1564)
                                                        _stmt_stack[-1].append(value_1565)
                                                        value_1566 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_1566)
                                                        value_1567 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_1565, value_1566)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1568 = local_t2p_l132_5f21fb8a24_1.get()
                                                                local_t2p_l279_6d31a1df08_1568 = value_1568
                                                                _roots.scopes[-1].append(local_t2p_l279_6d31a1df08_1568)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1570 = local_t2p_l279_6d31a1df08_1568
                                                                value_1571 = _Cell(value_1570)
                                                                _stmt_stack[-1].append(value_1571)
                                                                value_1572 = "notifyDeclaration"
                                                                value_1573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1572,))
                                                                _stmt_stack[-1].append(value_1573)
                                                                value_1574 = _Cell(value_1573)
                                                                _stmt_stack[-1].append(value_1574)
                                                                value_1575 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1571, value_1574)
                                                                _stmt_stack[-1].append(value_1575)
                                                                local_t2p_l280_ccb2842d97_1575 = value_1575
                                                                _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_1575)
                                                            with _roots.heap.statement_context:
                                                                value_1577 = local_t2p_l279_6d31a1df08_1568
                                                                value_1578 = _Cell(value_1577)
                                                                _stmt_stack[-1].append(value_1578)
                                                                value_1579 = local_t2p_l280_ccb2842d97_1575
                                                                value_1580 = _Cell(value_1579)
                                                                _stmt_stack[-1].append(value_1580)
                                                                value_1581 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1578, value_1580)
                                                                _stmt_stack[-1].append(value_1581)
                                                                local_t2p_l281_864fd093f5_1581 = value_1581
                                                                _roots.scopes[-1].append(local_t2p_l281_864fd093f5_1581)
                                                            value_1583 = local_t2p_l281_864fd093f5_1581
                                                            value_1584 = _Cell(value_1583)
                                                            _stmt_stack[-1].append(value_1584)
                                                            value_1585 = local_t2p_l279_6d31a1df08_1568
                                                            value_1586 = _Cell(value_1585)
                                                            _stmt_stack[-1].append(value_1586)
                                                            value_1587 = local_t2p_l280_ccb2842d97_1575
                                                            value_1588 = _Cell(value_1587)
                                                            _stmt_stack[-1].append(value_1588)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1589 = local_t2p_l278_ed361bf816_1562
                                                                    value_1590 = _Cell(value_1589)
                                                                    value_1591 = _Vector([value_1590], 1)
                                                                    local_t2p_l282_eccd916f33_1591 = _roots.bind(_Cell(value_1591))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1593 = _roots.keep(local_t2p_l282_eccd916f33_1591)
                                                                value_1594 = value_1593
                                                            value_1595 = _Cell(value_1594)
                                                            _stmt_stack[-1].append(value_1595)
                                                            value_1596 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1584, value_1586, value_1588, value_1595)
                                                            _stmt_stack[-1].append(value_1596)
                                                            value_1597 = value_1596
                                            value_1533()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1598():
                                                nonlocal local_t2p_l272_de3e04135b_1526
                                                _stmt_stack.append([])
                                                try:
                                                    value_1599 = local_t2p_l271_bf8de92c10_1521.get()
                                                    _stmt_stack[-1].append(value_1599)
                                                    value_1600 = _Cell(value_1599)
                                                    _stmt_stack[-1].append(value_1600)
                                                    value_1601 = local_t2p_l272_de3e04135b_1526
                                                    value_1602 = value_1601 + 1.0
                                                    value_1603 = _Cell(value_1602)
                                                    _stmt_stack[-1].append(value_1603)
                                                    value_1604 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_1600, value_1603)
                                                    local_t2p_l272_de3e04135b_1526 = value_1604
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1598()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_1529:
                                if value_1529.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l283_a60f7df81f_1604 = _roots.bind(_Cell(value_1529.value))
                                        with _roots.heap.statement_context:
                                            value_1606 = None
                                            try:
                                                try:
                                                    def value_1608():
                                                        nonlocal local_t2p_l272_de3e04135b_1526
                                                        with _roots.heap.statement_context:
                                                            value_1609 = local_t2p_l271_bf8de92c10_1521.get()
                                                            _stmt_stack[-1].append(value_1609)
                                                            value_1610 = _Cell(value_1609)
                                                            _stmt_stack[-1].append(value_1610)
                                                            value_1611 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1610)
                                                    value_1608()
                                                except _Thrown as value_1607:
                                                    if value_1607.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l284_dfa7d30a39_1611 = _roots.bind(_Cell(value_1607.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1607:
                                                value_1606 = value_1607
                                            if not isinstance(value_1606, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1606):
                                                        pass
                                                except BaseException as value_1607:
                                                    value_1606 = value_1607
                                            if value_1606 is not None:
                                                raise value_1606
                                        _stmt_stack.append([])
                                        try:
                                            value_1613 = local_t2p_l283_a60f7df81f_1604.get()
                                            _stmt_stack[-1].append(value_1613)
                                            raise _Thrown("_exception_1aae260824799b", value_1613, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_1529:
                            value_1528 = value_1529
                        if not isinstance(value_1528, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1528):
                                    _stmt_stack.append([])
                                    try:
                                        value_1614 = local_t2p_l271_bf8de92c10_1521.get()
                                        _stmt_stack[-1].append(value_1614)
                                        value_1615 = _Cell(value_1614)
                                        _stmt_stack[-1].append(value_1615)
                                        value_1616 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1615)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_1529:
                                value_1528 = value_1529
                        if value_1528 is not None:
                            raise value_1528
            _stmt_stack.append([])
            try:
                value_1617 = _Cell("")
                _stmt_stack[-1].append(value_1617)
                value_1618 = _Cell(0.0)
                _stmt_stack[-1].append(value_1618)
                value_1619 = _Cell("()=>{if(record.definition!==definition)return;record.definition=void 0;this.markFactoryDirty(record);if(definition.store!==void 0&&typeof definition.store!==`function`){const pinned=this.handleScopes.get(definition.store);if(pinned!==void 0&&--pinned.count===0)this.handleScopes.delete(definition.store)}this.releaseChildren(definition.children)}")
                _stmt_stack[-1].append(value_1619)
                value_1620 = _Cell(False)
                _stmt_stack[-1].append(value_1620)
                value_1621 = _Cell(True)
                _stmt_stack[-1].append(value_1621)
                value_1622 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_1622)
                value_1623 = _Cell(value_1622)
                _stmt_stack[-1].append(value_1623)
                value_1624 = local_t2p_l132_5f21fb8a24_1.get()
                _stmt_stack[-1].append(value_1624)
                value_1625 = _Cell(value_1624)
                _stmt_stack[-1].append(value_1625)
                value_1626 = local_t2p_l139_5521bc3a57_14
                value_1627 = _Cell(value_1626)
                _stmt_stack[-1].append(value_1627)
                value_1628 = local_t2p_l140_e536a2cffc_18
                value_1629 = _Cell(value_1628)
                _stmt_stack[-1].append(value_1629)
                def value_1630(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_1631 = capture0.get()
                        value_1632 = _Cell(value_1631)
                        value_1633 = capture1.get()
                        value_1634 = _storage._copy_1aae260824799b(value_1633, True)
                        value_1635 = _Cell(value_1634)
                        value_1636 = capture2.get()
                        value_1637 = _Cell(value_1636)
                        value_1638 = capture3.get()
                        value_1639 = _Cell(value_1638)
                        return value_1630(value_1632, value_1635, value_1637, value_1639)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6), (state, capture0, capture1, capture2, capture3,))
                value_1640 = _roots.keep(value_1630(value_1623, value_1625, value_1627, value_1629))
                value_1641 = _Cell(value_1640)
                _stmt_stack[-1].append(value_1641)
                value_1642 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_1617, value_1618, value_1619, value_1620, value_1621, value_1641)
                _stmt_stack[-1].append(value_1642)
                raise _Return(value_1642)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_1643)
                raise _Return(value_1643)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_3277____3f8dc17f8e = False
def fn_resource_0_mjs_t2p_method_3277____3f8dc17f8e(state, local_t2p_l291_5809a249c8_0, local_t2p_l292_88a9b18506_1, local_t2p_l293_f687b2b006_2, local_t2p_l294_45012bf809_3, local_t2p_l295_2000fa4f39_4):
    "Generated function: fn_resource_0_mjs_t2p_method_3277____3f8dc17f8e"
    global _linked_fn_resource_0_mjs_t2p_method_3277____3f8dc17f8e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_3277____3f8dc17f8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_3277____3f8dc17f8e = True
    with state._heap.frame(state, (local_t2p_l291_5809a249c8_0, local_t2p_l292_88a9b18506_1, local_t2p_l293_f687b2b006_2, local_t2p_l294_45012bf809_3, local_t2p_l295_2000fa4f39_4,)) as _roots:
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
                                value_6 = local_t2p_l294_45012bf809_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("factories")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l296_e9b6d1fa5b_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l296_e9b6d1fa5b_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l297_2848b409cc_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l297_2848b409cc_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l296_e9b6d1fa5b_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l297_2848b409cc_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l298_485020c907_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l298_485020c907_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l298_485020c907_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l296_e9b6d1fa5b_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l297_2848b409cc_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l295_2000fa4f39_4.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l299_75376850f1_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l299_75376850f1_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l300_5837fcac6d_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l300_5837fcac6d_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l300_5837fcac6d_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_47 = value_48
                    else:
                        value_49 = local_t2p_l300_5837fcac6d_38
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

_linked_fn_resource_0_mjs_t2p_fn_6960____017c12fa2c = False
def fn_resource_0_mjs_t2p_fn_6960____017c12fa2c(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1, local_t2p_l449_a4336b834a_2, local_t2p_l450_ac16e4845a_3, local_t2p_l451_be64301109_4, local_t2p_l452_bb5b1c697e_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_6960____017c12fa2c"
    global _linked_fn_resource_0_mjs_t2p_fn_6960____017c12fa2c, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_6960____017c12fa2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_6960____017c12fa2c = True
    with state._heap.frame(state, (local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1, local_t2p_l449_a4336b834a_2, local_t2p_l450_ac16e4845a_3, local_t2p_l451_be64301109_4, local_t2p_l452_bb5b1c697e_5,)) as _roots:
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
                                value_7 = local_t2p_l451_be64301109_4.get()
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
                                local_t2p_l453_89415d9cf4_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l453_89415d9cf4_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l453_89415d9cf4_13
                            value_16 = value_15.tag
                            value_17 = value_16 == 0
                            value_18 = value_17
                            if not value_17:
                                value_19 = local_t2p_l453_89415d9cf4_13
                                value_20 = value_19.tag
                                value_21 = value_20 == 1
                                value_18 = value_21
                            if value_18:
                                value_23 = 0.0
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_22 = value_24
                            else:
                                value_25 = local_t2p_l453_89415d9cf4_13
                                value_22 = value_25
                            value_26 = _roots.keep(value_22)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l452_bb5b1c697e_5.get()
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
                                local_t2p_l454_5c168e2a85_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l454_5c168e2a85_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l454_5c168e2a85_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 0
                            value_39 = value_38
                            if not value_38:
                                value_40 = local_t2p_l454_5c168e2a85_34
                                value_41 = value_40.tag
                                value_42 = value_41 == 1
                                value_39 = value_42
                            if value_39:
                                value_44 = 0.0
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_43 = value_45
                            else:
                                value_46 = local_t2p_l454_5c168e2a85_34
                                value_43 = value_46
                            value_47 = _roots.keep(value_43)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_27, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l455_0676711305_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l455_0676711305_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l455_0676711305_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_52)
                    if value_53:
                        value_55 = local_t2p_l455_0676711305_49
                        value_54 = value_55
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l451_be64301109_4.get()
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
                                local_t2p_l456_b9221b7e47_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l456_b9221b7e47_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = local_t2p_l456_b9221b7e47_62
                            value_65 = value_64.tag
                            value_66 = value_65 == 0
                            value_67 = value_66
                            if not value_66:
                                value_68 = local_t2p_l456_b9221b7e47_62
                                value_69 = value_68.tag
                                value_70 = value_69 == 1
                                value_67 = value_70
                            if value_67:
                                value_72 = 0.0
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_71 = value_73
                            else:
                                value_74 = local_t2p_l456_b9221b7e47_62
                                value_71 = value_74
                            value_75 = _roots.keep(value_71)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l452_bb5b1c697e_5.get()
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
                                local_t2p_l457_5c93c63624_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l457_5c93c63624_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_85 = local_t2p_l457_5c93c63624_83
                            value_86 = value_85.tag
                            value_87 = value_86 == 0
                            value_88 = value_87
                            if not value_87:
                                value_89 = local_t2p_l457_5c93c63624_83
                                value_90 = value_89.tag
                                value_91 = value_90 == 1
                                value_88 = value_91
                            if value_88:
                                value_93 = 0.0
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_93,))
                                _stmt_stack[-1].append(value_94)
                                value_92 = value_94
                            else:
                                value_95 = local_t2p_l457_5c93c63624_83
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

_linked_fn_resource_0_mjs_t2p_call_6960____7de441961a = False
def fn_resource_0_mjs_t2p_call_6960____7de441961a(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, local_t2p_l462_8dbc4a143e_4):
    "Generated function: fn_resource_0_mjs_t2p_call_6960____7de441961a"
    global _linked_fn_resource_0_mjs_t2p_call_6960____7de441961a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_6960____7de441961a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_6960____7de441961a = True
    with state._heap.frame(state, (local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, local_t2p_l462_8dbc4a143e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l458_738c2d6f83_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l462_8dbc4a143e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l459_f025a8fe43_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l460_9b507ad7c4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l462_8dbc4a143e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l462_8dbc4a143e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_resource_0_mjs_t2p_fn_6960____017c12fa2c(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_call_7058____64b56055d4 = False
def fn_resource_0_mjs_t2p_call_7058____64b56055d4(state, local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3, local_t2p_l475_7e914a0058_4):
    "Generated function: fn_resource_0_mjs_t2p_call_7058____64b56055d4"
    global _linked_fn_resource_0_mjs_t2p_call_7058____64b56055d4, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_7058____64b56055d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_7058____64b56055d4 = True
    with state._heap.frame(state, (local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3, local_t2p_l475_7e914a0058_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l471_c83676c4ec_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l475_7e914a0058_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l472_0e053d156a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l473_c953517ffb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l475_7e914a0058_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l475_7e914a0058_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_7058____66c448821f(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_fn_7687____d66a61fd73 = False
def fn_resource_0_mjs_t2p_fn_7687____d66a61fd73(state, local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l493_fa8f39ed4f_5, local_t2p_l494_ab787e6efb_6, local_t2p_l495_67f356c5ec_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_7687____d66a61fd73"
    global _linked_fn_resource_0_mjs_t2p_fn_7687____d66a61fd73, unit_3d0c4d3b503e, unit_51fda80c043a, unit_6f581fc356f0, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_7687____d66a61fd73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_7687____d66a61fd73 = True
    with state._heap.frame(state, (local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l493_fa8f39ed4f_5, local_t2p_l494_ab787e6efb_6, local_t2p_l495_67f356c5ec_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("entries")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l496_5b2a6fdfe1_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l496_5b2a6fdfe1_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l496_5b2a6fdfe1_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "includes"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l497_ae6655a79d_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l497_ae6655a79d_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l496_5b2a6fdfe1_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l497_ae6655a79d_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l498_469f77a78e_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l498_469f77a78e_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l498_469f77a78e_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l496_5b2a6fdfe1_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l497_ae6655a79d_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l492_e3178678e3_4.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_38], 1))
                            local_t2p_l499_e1383f4d52_39 = _roots.bind(_Cell(value_39))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l499_e1383f4d52_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_30, value_32, value_34, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_46)
                value_48 = not (value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_51)
                if value_52:
                    try:
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_53)
                        return value_53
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
                        value_54 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l500_93817ce5d7_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l500_93817ce5d7_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = "entries"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_58,))
                        local_t2p_l501_1fb8749e80_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l501_1fb8749e80_59)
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
                                    value_61 = local_t2p_l491_126243e8fb_3.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("entries")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_64, value_65)
                                    _stmt_stack[-1].append(value_66)
                                    local_t2p_l502_99e128b1e4_66 = value_66
                                    _roots.scopes[-1].append(local_t2p_l502_99e128b1e4_66)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l502_99e128b1e4_66
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = "filter"
                                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_70,))
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_69, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    local_t2p_l503_ed16e6bea3_73 = value_73
                                    _roots.scopes[-1].append(local_t2p_l503_ed16e6bea3_73)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l502_99e128b1e4_66
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = local_t2p_l503_ed16e6bea3_73
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_76, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l504_6040cb87d3_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l504_6040cb87d3_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = local_t2p_l504_6040cb87d3_79
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = local_t2p_l502_99e128b1e4_66
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l503_ed16e6bea3_73
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_87 = _Cell("")
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell("e=>e!==entry")
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(False)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(True)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l488_78b76163f2_0.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = local_t2p_l492_e3178678e3_4.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        def value_96(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_7762____fc19ac89e0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_97 = capture0.get()
                                                value_98 = _Cell(value_97)
                                                value_99 = capture1.get()
                                                value_100 = _Cell(value_99)
                                                return value_96(value_98, value_100)
                                            return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_7762____fc19ac89e0, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_7762____fc19ac89e0), (state, capture0, capture1,))
                                        value_101 = _roots.keep(value_96(value_93, value_95))
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_87, value_88, value_89, value_90, value_91, value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _roots.keep(_Vector([value_104], 1))
                                        local_t2p_l505_c54c4e8bce_105 = _roots.bind(_Cell(value_105))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_107 = _roots.keep(local_t2p_l505_c54c4e8bce_105)
                                    value_108 = value_107
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_82, value_84, value_86, value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = value_110
                            local_t2p_l506_edb8dfdf9f_111 = value_111
                            _roots.scopes[-1].append(local_t2p_l506_edb8dfdf9f_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l500_93817ce5d7_56
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l501_1fb8749e80_59
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l506_edb8dfdf9f_111
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(True)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_114, value_116, value_118, value_119)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_121 = local_t2p_l506_edb8dfdf9f_111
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_124 = local_t2p_l489_42336b02b8_1.get()
                        local_t2p_l507_974132fc1e_124 = value_124
                        _roots.scopes[-1].append(local_t2p_l507_974132fc1e_124)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_126 = local_t2p_l507_974132fc1e_124
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = "markDirty"
                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_128,))
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_127, value_130)
                        _stmt_stack[-1].append(value_131)
                        local_t2p_l508_c00033ee7a_131 = value_131
                        _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_131)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l507_974132fc1e_124
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l508_c00033ee7a_131
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_134, value_136)
                        _stmt_stack[-1].append(value_137)
                        local_t2p_l509_30ff9f5cf5_137 = value_137
                        _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_137)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = local_t2p_l509_30ff9f5cf5_137
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = local_t2p_l507_974132fc1e_124
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = local_t2p_l508_c00033ee7a_131
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_145 = local_t2p_l490_58e23165ad_2.get()
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell("name")
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_146, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = local_t2p_l491_126243e8fb_3.get()
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _roots.keep(_Vector([value_149, value_153], 2))
                            local_t2p_l510_f728cb540b_154 = _roots.bind(_Cell(value_154))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_156 = _roots.keep(local_t2p_l510_f728cb540b_154)
                        value_157 = value_156
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_140, value_142, value_144, value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = value_159
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_161 = local_t2p_l489_42336b02b8_1.get()
                        local_t2p_l511_fda375da5f_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l511_fda375da5f_161)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l511_fda375da5f_161
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = "releaseEntry"
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_165,))
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_164, value_167)
                        _stmt_stack[-1].append(value_168)
                        local_t2p_l512_06d1e42187_168 = value_168
                        _roots.scopes[-1].append(local_t2p_l512_06d1e42187_168)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_170 = local_t2p_l511_fda375da5f_161
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = local_t2p_l512_06d1e42187_168
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_171, value_173)
                        _stmt_stack[-1].append(value_174)
                        local_t2p_l513_e75f8ec5d5_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_174)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_176 = local_t2p_l513_e75f8ec5d5_174
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = local_t2p_l511_fda375da5f_161
                    value_179 = _Cell(value_178)
                    _stmt_stack[-1].append(value_179)
                    value_180 = local_t2p_l512_06d1e42187_168
                    value_181 = _Cell(value_180)
                    _stmt_stack[-1].append(value_181)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_182 = local_t2p_l492_e3178678e3_4.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _roots.keep(_Vector([value_185], 1))
                            local_t2p_l514_a1b60fd3d9_186 = _roots.bind(_Cell(value_186))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_188 = _roots.keep(local_t2p_l514_a1b60fd3d9_186)
                        value_189 = value_188
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_177, value_179, value_181, value_190)
                    _stmt_stack[-1].append(value_191)
                    value_192 = value_191
            except (_Return, _Thrown) as _stmt_error:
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
                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_193)
                return value_193
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_7835____8652ade48b = False
def fn_resource_0_mjs_t2p_method_7835____8652ade48b(state, local_t2p_l734_5594816b35_0, local_t2p_l735_f2e3b34d93_1, local_t2p_l736_ceda6febf0_2, local_t2p_l737_ae3796d40f_3, local_t2p_l738_fd51c84d26_4):
    "Generated function: fn_resource_0_mjs_t2p_method_7835____8652ade48b"
    global _linked_fn_resource_0_mjs_t2p_method_7835____8652ade48b, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_7835____8652ade48b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_7835____8652ade48b = True
    with state._heap.frame(state, (local_t2p_l734_5594816b35_0, local_t2p_l735_f2e3b34d93_1, local_t2p_l736_ceda6febf0_2, local_t2p_l737_ae3796d40f_3, local_t2p_l738_fd51c84d26_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_6 = local_t2p_l737_ae3796d40f_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("records")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l739_4aee615c49_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l739_4aee615c49_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l739_4aee615c49_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "values"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l740_230f100a43_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l740_230f100a43_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l739_4aee615c49_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l740_230f100a43_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l741_e8080ec6eb_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l741_e8080ec6eb_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l741_e8080ec6eb_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l739_4aee615c49_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l740_230f100a43_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = _Vector([], 0)
                                    local_t2p_l742_10aee942ea_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l742_10aee942ea_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l743_aba8945b7f_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l743_aba8945b7f_38.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(0.0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_41, value_42)
                        local_t2p_l744_2ee26dfba0_43 = value_43
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_47 = local_t2p_l744_2ee26dfba0_43
                                            value_48 = value_47 >= 0.0
                                            value_49 = value_48
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_49:
                                            break
                                        try:
                                            def value_50():
                                                nonlocal local_t2p_l744_2ee26dfba0_43
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l743_aba8945b7f_38.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = local_t2p_l744_2ee26dfba0_43
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_52, value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        local_t2p_l745_f8b0d923a9_55 = value_55
                                                        _roots.scopes[-1].append(local_t2p_l745_f8b0d923a9_55)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_57 = local_t2p_l745_f8b0d923a9_55
                                                                value_58 = _Cell(value_57)
                                                                _stmt_stack[-1].append(value_58)
                                                                value_59 = _Cell("entries")
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_58, value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                local_t2p_l746_59fb67cb5d_60 = value_60
                                                                _roots.scopes[-1].append(local_t2p_l746_59fb67cb5d_60)
                                                            with _roots.heap.statement_context:
                                                                value_62 = local_t2p_l746_59fb67cb5d_60
                                                                value_63 = _Cell(value_62)
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = "includes"
                                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_64,))
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = _Cell(value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_63, value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                local_t2p_l747_6887dac200_67 = value_67
                                                                _roots.scopes[-1].append(local_t2p_l747_6887dac200_67)
                                                            with _roots.heap.statement_context:
                                                                value_69 = local_t2p_l746_59fb67cb5d_60
                                                                value_70 = _Cell(value_69)
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = local_t2p_l747_6887dac200_67
                                                                value_72 = _Cell(value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_70, value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                local_t2p_l748_c69dc87999_73 = value_73
                                                                _roots.scopes[-1].append(local_t2p_l748_c69dc87999_73)
                                                            value_75 = local_t2p_l748_c69dc87999_73
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = local_t2p_l746_59fb67cb5d_60
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = local_t2p_l747_6887dac200_67
                                                            value_80 = _Cell(value_79)
                                                            _stmt_stack[-1].append(value_80)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_81 = local_t2p_l738_fd51c84d26_4.get()
                                                                    value_82 = _Cell(value_81)
                                                                    value_83 = _Vector([value_82], 1)
                                                                    local_t2p_l749_43b5bcfde9_83 = _roots.bind(_Cell(value_83))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_85 = _roots.keep(local_t2p_l749_43b5bcfde9_83)
                                                                value_86 = value_85
                                                            value_87 = _Cell(value_86)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_76, value_78, value_80, value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = value_88
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_90)
                                                        if value_91:
                                                            with _roots.heap.statement_context:
                                                                value_92 = True
                                                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_92,))
                                                                _stmt_stack[-1].append(value_93)
                                                                raise _Return(value_93)
                                                        else:
                                                            pass
                                            value_50()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_94():
                                                nonlocal local_t2p_l744_2ee26dfba0_43
                                                _stmt_stack.append([])
                                                try:
                                                    value_95 = local_t2p_l743_aba8945b7f_38.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = local_t2p_l744_2ee26dfba0_43
                                                    value_98 = value_97 + 1.0
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_96, value_99)
                                                    local_t2p_l744_2ee26dfba0_43 = value_100
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_94()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_46:
                                if value_46.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l750_a99328a5cb_100 = _roots.bind(_Cell(value_46.value))
                                        with _roots.heap.statement_context:
                                            value_102 = None
                                            try:
                                                try:
                                                    def value_104():
                                                        nonlocal local_t2p_l744_2ee26dfba0_43
                                                        with _roots.heap.statement_context:
                                                            value_105 = local_t2p_l743_aba8945b7f_38.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _Cell(value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_106)
                                                    value_104()
                                                except _Thrown as value_103:
                                                    if value_103.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l751_0ff01b33b6_107 = _roots.bind(_Cell(value_103.value))
                                                    else:
                                                        raise
                                            except BaseException as value_103:
                                                value_102 = value_103
                                            if not isinstance(value_102, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_102):
                                                        pass
                                                except BaseException as value_103:
                                                    value_102 = value_103
                                            if value_102 is not None:
                                                raise value_102
                                        _stmt_stack.append([])
                                        try:
                                            value_109 = local_t2p_l750_a99328a5cb_100.get()
                                            _stmt_stack[-1].append(value_109)
                                            raise _Thrown("_exception_1aae260824799b", value_109, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_46:
                            value_45 = value_46
                        if not isinstance(value_45, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_45):
                                    _stmt_stack.append([])
                                    try:
                                        value_110 = local_t2p_l743_aba8945b7f_38.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_111)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_46:
                                value_45 = value_46
                        if value_45 is not None:
                            raise value_45
            _stmt_stack.append([])
            try:
                value_113 = False
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_113,))
                _stmt_stack[-1].append(value_114)
                raise _Return(value_114)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_115)
                raise _Return(value_115)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_8454____02f91b370e = False
def fn_resource_0_mjs_t2p_method_8454____02f91b370e(state, local_t2p_l817_3c945fe32a_0, local_t2p_l818_9c61db4393_1, local_t2p_l819_ac1b72ef0e_2, local_t2p_l820_155c17c366_3, local_t2p_l821_1fd1a58e33_4):
    "Generated function: fn_resource_0_mjs_t2p_method_8454____02f91b370e"
    global _linked_fn_resource_0_mjs_t2p_method_8454____02f91b370e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_8454____02f91b370e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_8454____02f91b370e = True
    with state._heap.frame(state, (local_t2p_l817_3c945fe32a_0, local_t2p_l818_9c61db4393_1, local_t2p_l819_ac1b72ef0e_2, local_t2p_l820_155c17c366_3, local_t2p_l821_1fd1a58e33_4,)) as _roots:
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
                                value_6 = local_t2p_l820_155c17c366_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("records")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l822_2e65f76d5d_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l822_2e65f76d5d_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l823_f61a35aebc_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l823_f61a35aebc_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l822_2e65f76d5d_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l823_f61a35aebc_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l824_24222d541b_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l824_24222d541b_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l824_24222d541b_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l822_2e65f76d5d_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l823_f61a35aebc_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l821_1fd1a58e33_4.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l825_ee2860b1a6_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l825_ee2860b1a6_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l826_eb84f48600_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l826_eb84f48600_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l826_eb84f48600_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l826_eb84f48600_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_47 = value_48
                    else:
                        value_49 = local_t2p_l826_eb84f48600_38
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("spec")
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

_linked_fn_resource_0_mjs_t2p_call_12896____95734f95a1 = False
def fn_resource_0_mjs_t2p_call_12896____95734f95a1(state, local_t2p_l1643_d4ad2a95d2_0, local_t2p_l1644_911c238d9f_1, local_t2p_l1645_351ce8d156_2, local_t2p_l1646_078e8ba391_3, local_t2p_l1647_caa9f391ae_4):
    "Generated function: fn_resource_0_mjs_t2p_call_12896____95734f95a1"
    global _linked_fn_resource_0_mjs_t2p_call_12896____95734f95a1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_12896____95734f95a1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_12896____95734f95a1 = True
    with state._heap.frame(state, (local_t2p_l1643_d4ad2a95d2_0, local_t2p_l1644_911c238d9f_1, local_t2p_l1645_351ce8d156_2, local_t2p_l1646_078e8ba391_3, local_t2p_l1647_caa9f391ae_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1643_d4ad2a95d2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1644_911c238d9f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1645_351ce8d156_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1646_078e8ba391_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a75de213592d.fn_resource_0_mjs_t2p_method_12896____e0dc0710b9(state, value_7, value_9, value_11, value_13)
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
