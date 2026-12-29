# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9852_0bb70047eb = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_9852_0bb70047eb(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, local_t2p_l239_4a1fc9c484_3, local_t2p_l240_b2de68daa3_4, local_t2p_l241_ea025e53d8_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_9852_0bb70047eb"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9852_0bb70047eb, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c99dae8318a7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9852_0bb70047eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9852_0bb70047eb = True
    with state._heap.frame(state, (local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, local_t2p_l239_4a1fc9c484_3, local_t2p_l240_b2de68daa3_4, local_t2p_l241_ea025e53d8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("vendor_cordis_src_reflect_ts:4108")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2), (state, ))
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
                    try:
                        value_20 = local_t2p_l241_ea025e53d8_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = _Vector([value_21], 1)
                        local_t2p_l242_b6edf2537f_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l242_b6edf2537f_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                if value_31:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_32 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(True)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l243_ca8ea9adc4_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l243_ca8ea9adc4_34
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = "has"
                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_37, value_40)
                                _stmt_stack[-1].append(value_41)
                                local_t2p_l244_a1c0e986e2_41 = value_41
                                _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_41)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l243_ca8ea9adc4_34
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l244_a1c0e986e2_41
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_44, value_46)
                                _stmt_stack[-1].append(value_47)
                                local_t2p_l245_2dbae27358_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l245_2dbae27358_47)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = local_t2p_l245_2dbae27358_47
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l243_ca8ea9adc4_34
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l244_a1c0e986e2_41
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            with _roots.heap.scope_context:
                                try:
                                    value_55 = local_t2p_l240_b2de68daa3_4.get()
                                    value_56 = _Cell(value_55)
                                    value_57 = local_t2p_l241_ea025e53d8_5.get()
                                    value_58 = _Cell(value_57)
                                    value_59 = _Vector([value_56, value_58], 2)
                                    local_t2p_l246_0cb76d6b74_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = _roots.keep(local_t2p_l246_0cb76d6b74_59)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_50, value_52, value_54, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = value_64
                        _roots.operands[0].append(value_65)
                        return value_65
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(True)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l247_8ba40fafca_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l247_8ba40fafca_68
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = "has"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l248_babe08786a_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l248_babe08786a_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l247_8ba40fafca_68
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l248_babe08786a_75
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l249_fdaedc4341_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = local_t2p_l249_fdaedc4341_81
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l247_8ba40fafca_68
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l248_babe08786a_75
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    with _roots.heap.scope_context:
                        try:
                            value_89 = local_t2p_l240_b2de68daa3_4.get()
                            value_90 = _Cell(value_89)
                            value_91 = local_t2p_l241_ea025e53d8_5.get()
                            value_92 = _Cell(value_91)
                            value_93 = _Vector([value_90, value_92], 2)
                            local_t2p_l250_56655f14ae_93 = _roots.bind(_Cell(value_93))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = _roots.keep(local_t2p_l250_56655f14ae_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                if value_101:
                    try:
                        value_102 = True
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                        _roots.operands[0].append(value_103)
                        return value_103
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
                value_104 = local_t2p_l240_b2de68daa3_4.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("reflect")
                _stmt_stack[-1].append(value_106)
                value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_105, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("props")
                _stmt_stack[-1].append(value_109)
                value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l241_ea025e53d8_5.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_111, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_115)
                value_117 = not (value_116)
                value_118 = value_117
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_120)
                value_122 = not (value_121)
                value_123 = value_122
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                _stmt_stack[-1].append(value_124)
                _roots.operands[0].append(value_124)
                return value_124
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__b558307ff1 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__b558307ff1(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, local_t2p_l288_8122bdc4d3_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__b558307ff1"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__b558307ff1, unit_232313f05355, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__b558307ff1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__b558307ff1 = True
    with state._heap.frame(state, (local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, local_t2p_l288_8122bdc4d3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("key")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l289_4cb4af9464_8 = value_8
                _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("impl")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l290_3751000242_12 = value_12
                _roots.scopes[-1].append(local_t2p_l290_3751000242_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l289_4cb4af9464_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l285_2425caa580_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("ctx")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("symbols")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("symbols")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("isolate")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_20, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l286_8dc26dbca8_2.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_31, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l290_3751000242_12
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l285_2425caa580_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("store")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l289_4cb4af9464_8
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_43, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l290_3751000242_12
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                value_56 = not (value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = _Cell("Error")
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(True)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_65 = "cannot set property \""
                                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l286_8dc26dbca8_2.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = "\" without provide"
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_71, value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_67, value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _roots.keep(_Vector([value_78], 1))
                                local_t2p_l291_5809a249c8_79 = _roots.bind(_Cell(value_79))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_81 = _roots.keep(local_t2p_l291_5809a249c8_79)
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_64, value_83)
                        _stmt_stack[-1].append(value_84)
                        raise _Thrown("_exception_e18b50ad06c684", value_84, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l290_3751000242_12
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("ctx")
                _stmt_stack[-1].append(value_89)
                value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("fiber")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l285_2425caa580_1.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("ctx")
                _stmt_stack[-1].append(value_97)
                value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("fiber")
                _stmt_stack[-1].append(value_100)
                value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_94, value_102)
                value_104 = not (value_103)
                value_105 = value_104
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_107)
                if value_108:
                    _stmt_stack.append([])
                    try:
                        value_109 = _Cell("Error")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(True)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_113 = "cannot set property \""
                                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = local_t2p_l286_8dc26dbca8_2.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = "\" in multiple fibers"
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_119, value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_115, value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _roots.keep(_Vector([value_126], 1))
                                local_t2p_l292_88a9b18506_127 = _roots.bind(_Cell(value_127))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_129 = _roots.keep(local_t2p_l292_88a9b18506_127)
                            value_130 = value_129
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_112, value_131)
                        _stmt_stack[-1].append(value_132)
                        raise _Thrown("_exception_e18b50ad06c684", value_132, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_133 = local_t2p_l290_3751000242_12
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l293_f687b2b006_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l293_f687b2b006_135)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = "value"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                        local_t2p_l294_45012bf809_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l294_45012bf809_138)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_140 = local_t2p_l287_01dde00aec_3.get()
                            local_t2p_l295_2000fa4f39_140 = value_140
                            _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_140)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_142 = local_t2p_l293_f687b2b006_135
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l294_45012bf809_138
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = local_t2p_l295_2000fa4f39_140
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(True)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_143, value_145, value_147, value_148)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_150 = local_t2p_l295_2000fa4f39_140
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
                value_153 = True
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_153,))
                _stmt_stack[-1].append(value_154)
                raise _Return(value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_155)
                raise _Return(value_155)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7290e81d7f = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_7290e81d7f(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, local_t2p_l306_e215249c92_2, local_t2p_l307_165bfd6498_3, local_t2p_l308_3e54626ab3_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_7290e81d7f"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7290e81d7f, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c99dae8318a7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7290e81d7f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7290e81d7f = True
    with state._heap.frame(state, (local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, local_t2p_l306_e215249c92_2, local_t2p_l307_165bfd6498_3, local_t2p_l308_3e54626ab3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l308_3e54626ab3_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("ctx")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("fiber")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("provisions")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l309_1a90556cb8_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l309_1a90556cb8_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "delete"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l310_3975a271aa_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l310_3975a271aa_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l309_1a90556cb8_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l310_3975a271aa_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l311_53ad2dc0e0_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l311_53ad2dc0e0_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l309_1a90556cb8_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l310_3975a271aa_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l306_e215249c92_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l312_ab6f8b126c_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l312_ab6f8b126c_42)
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
                value_49 = local_t2p_l308_3e54626ab3_4.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l304_f7bf752b09_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l305_b60955803d_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l306_e215249c92_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l307_165bfd6498_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_1_a75a82d34f(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        return value_59(value_62, value_65, value_67, value_69)
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_1_a75a82d34f, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_1_a75a82d34f), (state, capture0, capture1, capture2, capture3,))
                value_70 = _roots.keep(value_59(value_52, value_54, value_56, value_58))
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1560_3ee2d27903 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1560_3ee2d27903(state, local_t2p_l561_b018810c9d_0, local_t2p_l562_5ff29ab6b7_1, local_t2p_l563_4270d02cdb_2, local_t2p_l564_efa1141083_3, local_t2p_l565_579a05e406_4, local_t2p_l566_9f1d9cc683_5, local_t2p_l567_87123bd059_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1560_3ee2d27903"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1560_3ee2d27903, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e52c2eb7c37a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1560_3ee2d27903:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1560_3ee2d27903 = True
    with state._heap.frame(state, (local_t2p_l561_b018810c9d_0, local_t2p_l562_5ff29ab6b7_1, local_t2p_l563_4270d02cdb_2, local_t2p_l564_efa1141083_3, local_t2p_l565_579a05e406_4, local_t2p_l566_9f1d9cc683_5, local_t2p_l567_87123bd059_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l562_5ff29ab6b7_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("props")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l563_4270d02cdb_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsIn_394998____501b123f07(state, value_12, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("Error")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(True)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_24 = "property \""
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l563_4270d02cdb_2.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_26, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = "\" is already declared as "
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l562_5ff29ab6b7_1.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("props")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l563_4270d02cdb_2.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_40, value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("type")
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = ""
                                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_49, value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_35, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_32, value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _roots.keep(_Vector([value_58], 1))
                                local_t2p_l568_4d938ee070_59 = _roots.bind(_Cell(value_59))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l568_4d938ee070_59)
                            value_62 = value_61
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_23, value_63)
                        _stmt_stack[-1].append(value_64)
                        raise _Thrown("_exception_e18b50ad06c684", value_64, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_65 = local_t2p_l562_5ff29ab6b7_1.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("props")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l569_e4066fede4_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l569_e4066fede4_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l563_4270d02cdb_2.get()
                        local_t2p_l570_031a6232cd_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l570_031a6232cd_70)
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
                                    value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_72)
                                    local_t2p_l571_1d9b267f7c_72 = value_72
                                    _roots.scopes[-1].append(local_t2p_l571_1d9b267f7c_72)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l571_1d9b267f7c_72
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("type")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = "accessor"
                                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_75, value_76, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l571_1d9b267f7c_72
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l564_efa1141083_3.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_82, value_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = local_t2p_l571_1d9b267f7c_72
                                value_87 = value_86
                            local_t2p_l572_9c6a68fa26_87 = value_87
                            _roots.scopes[-1].append(local_t2p_l572_9c6a68fa26_87)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l569_e4066fede4_68
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l570_031a6232cd_70
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l572_9c6a68fa26_87
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(True)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_90, value_92, value_94, value_95)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_97 = local_t2p_l572_9c6a68fa26_87
                        value_98 = value_97
                    value_99 = _roots.keep(value_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_100 = _Cell("")
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(0.0)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("")
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(False)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(True)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l561_b018810c9d_0.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l562_5ff29ab6b7_1.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l563_4270d02cdb_2.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                def value_111(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_15_606851d4d5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_112 = capture0.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture1.get()
                        value_115 = _storage._copy_e18b50ad06c684(value_114, True)
                        value_116 = _Cell(value_115)
                        value_117 = capture2.get()
                        value_118 = _storage._copy_e18b50ad06c684(value_117, True)
                        value_119 = _Cell(value_118)
                        return value_111(value_113, value_116, value_119)
                    return _Function(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_15_606851d4d5, invoke, clone, state._function_code(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_15_606851d4d5), (state, capture0, capture1, capture2,))
                value_120 = _roots.keep(value_111(value_106, value_108, value_110))
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_100, value_101, value_102, value_103, value_104, value_121)
                _stmt_stack[-1].append(value_122)
                raise _Return(value_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_123)
                raise _Return(value_123)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d(state, local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5, local_t2p_l661_e945fede9b_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d, unit_af5f5a333bcf, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d = True
    with state._heap.frame(state, (local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5, local_t2p_l661_e945fede9b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l655_353af15445_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l656_cd98ff9fb5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l657_7d4f4a1a81_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l661_e945fede9b_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l658_63d3135f75_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l659_baca5b472a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l660_4f8a1c8e3f_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l661_e945fede9b_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l661_e945fede9b_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l661_e945fede9b_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(2.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_fn_1709_976ba250ab(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26, value_31, value_36)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__704d80ec0e = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__704d80ec0e(state, local_t2p_l821_1fd1a58e33_0, local_t2p_l822_2e65f76d5d_1, local_t2p_l823_f61a35aebc_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__704d80ec0e"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__704d80ec0e, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__704d80ec0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__704d80ec0e = True
    with state._heap.frame(state, (local_t2p_l821_1fd1a58e33_0, local_t2p_l822_2e65f76d5d_1, local_t2p_l823_f61a35aebc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l822_2e65f76d5d_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("ctx")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l823_f61a35aebc_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_16, value_18], 2))
                        local_t2p_l824_24222d541b_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l824_24222d541b_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_23, value_24, value_25)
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
            try:
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_27)
                return value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_c313bece79 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_c313bece79(state, local_t2p_l913_fad8ad5d81_0, local_t2p_l914_cc39e8f058_1, local_t2p_l915_8f4ac80bf9_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_c313bece79"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_c313bece79, unit_c5fed1039dd5, unit_c99dae8318a7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_c313bece79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_c313bece79 = True
    with state._heap.frame(state, (local_t2p_l913_fad8ad5d81_0, local_t2p_l914_cc39e8f058_1, local_t2p_l915_8f4ac80bf9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l913_fad8ad5d81_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l914_cc39e8f058_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l915_8f4ac80bf9_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_method__2ccf9b77ea(state, value_5, value_7, value_12)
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
