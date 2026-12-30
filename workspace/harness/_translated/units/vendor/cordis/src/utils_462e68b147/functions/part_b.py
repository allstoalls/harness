# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd = False
def fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4):
    "Generated function: fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd"
    global _linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd, unit_0173f15dd311, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("result")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l11_3de17e38ad_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9_48b1474cb7_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Object")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("prototype")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l10_bfb1783f2d_4.get()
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
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l11_3de17e38ad_8.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Object")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l12_ce5cecb714_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l12_ce5cecb714_29
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = "create"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l13_7c5e0b83ce_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l12_ce5cecb714_29
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l13_7c5e0b83ce_36
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l14_1e0578a88a_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = local_t2p_l14_1e0578a88a_42
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l12_ce5cecb714_29
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l13_7c5e0b83ce_36
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_50 = _Cell("vendor_cordis_src_utils_ts:3281")
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("joinPrototype")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(2.0)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(True)
                            _stmt_stack[-1].append(value_55)
                            def value_56():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_56()
                                return _Function(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85, invoke, clone, state._function_code(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85), (state, ))
                            value_57 = _roots.keep(value_56())
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_50, value_51, value_52, value_53, value_54, value_55, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_63 = _Cell("Object")
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = _Cell(True)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_63, value_64)
                                            _stmt_stack[-1].append(value_65)
                                            local_t2p_l15_c11a0aeb31_65 = value_65
                                            _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_65)
                                        with _roots.heap.statement_context:
                                            value_67 = local_t2p_l15_c11a0aeb31_65
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = "getPrototypeOf"
                                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_68, value_71)
                                            _stmt_stack[-1].append(value_72)
                                            local_t2p_l16_0ee134e0ea_72 = value_72
                                            _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_72)
                                        with _roots.heap.statement_context:
                                            value_74 = local_t2p_l15_c11a0aeb31_65
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = local_t2p_l16_0ee134e0ea_72
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_75, value_77)
                                            _stmt_stack[-1].append(value_78)
                                            local_t2p_l17_abcbcd630c_78 = value_78
                                            _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_78)
                                        value_80 = local_t2p_l17_abcbcd630c_78
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = local_t2p_l15_c11a0aeb31_65
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = local_t2p_l16_0ee134e0ea_72
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        def value_86():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_87 = local_t2p_l9_48b1474cb7_3.get()
                                                    value_88 = _Cell(value_87)
                                                    value_89 = _Vector([value_88], 1)
                                                    local_t2p_l18_8601e4b9fd_89 = _roots.bind(_Cell(value_89))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_91 = _roots.keep(local_t2p_l18_8601e4b9fd_89)
                                                value_92 = value_91
                                            return value_92
                                        value_93 = _roots.keep(value_86())
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_81, value_83, value_85, value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = value_95
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l10_bfb1783f2d_4.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _roots.keep(_Vector([value_97, value_99], 2))
                                    local_t2p_l19_4c1a73dcb3_100 = _roots.bind(_Cell(value_100))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_102 = _roots.keep(local_t2p_l19_4c1a73dcb3_100)
                                value_103 = value_102
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell("joinPrototype")
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(True)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_60, value_62, value_104, value_105, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _roots.keep(_Vector([value_108], 1))
                            local_t2p_l20_414de710bd_109 = _roots.bind(_Cell(value_109))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_111 = _roots.keep(local_t2p_l20_414de710bd_109)
                        value_112 = value_111
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = value_114
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_116)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_118 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(True)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_118, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l21_5df930dc86_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_120)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l21_5df930dc86_120
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = "ownKeys"
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_123, value_126)
                                _stmt_stack[-1].append(value_127)
                                local_t2p_l22_ac72df1520_127 = value_127
                                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_127)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_129 = local_t2p_l21_5df930dc86_120
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = local_t2p_l22_ac72df1520_127
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_130, value_132)
                                _stmt_stack[-1].append(value_133)
                                local_t2p_l23_70c7383ef8_133 = value_133
                                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_133)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_135 = local_t2p_l23_70c7383ef8_133
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l21_5df930dc86_120
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = local_t2p_l22_ac72df1520_127
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            with _roots.heap.scope_context:
                                try:
                                    value_141 = local_t2p_l9_48b1474cb7_3.get()
                                    value_142 = _Cell(value_141)
                                    value_143 = _Vector([value_142], 1)
                                    local_t2p_l24_80c640f929_143 = _roots.bind(_Cell(value_143))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_145 = _roots.keep(local_t2p_l24_80c640f929_143)
                                value_146 = value_145
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_136, value_138, value_140, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l25_e68f9c066f_151 = _roots.bind(_Cell(value_151))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l25_e68f9c066f_151.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(0.0)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_154, value_155)
                        local_t2p_l26_3953cfda15_156 = value_156
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_158 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_160 = local_t2p_l26_3953cfda15_156
                                            value_161 = value_160 >= 0.0
                                            value_162 = value_161
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_162:
                                            break
                                        try:
                                            def value_163():
                                                nonlocal local_t2p_l26_3953cfda15_156
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_164 = local_t2p_l25_e68f9c066f_151.get()
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = local_t2p_l26_3953cfda15_156
                                                        value_167 = _Cell(value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_165, value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        local_t2p_l27_bbe1d21ecf_168 = value_168
                                                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_168)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_170 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = _Cell(True)
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_170, value_171)
                                                                _stmt_stack[-1].append(value_172)
                                                                local_t2p_l28_fa5f01525c_172 = value_172
                                                                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_172)
                                                            with _roots.heap.statement_context:
                                                                value_174 = local_t2p_l28_fa5f01525c_172
                                                                value_175 = _Cell(value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                value_176 = "defineProperty"
                                                                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_175, value_178)
                                                                _stmt_stack[-1].append(value_179)
                                                                local_t2p_l29_4c5d1997b2_179 = value_179
                                                                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_179)
                                                            with _roots.heap.statement_context:
                                                                value_181 = local_t2p_l28_fa5f01525c_172
                                                                value_182 = _Cell(value_181)
                                                                _stmt_stack[-1].append(value_182)
                                                                value_183 = local_t2p_l29_4c5d1997b2_179
                                                                value_184 = _Cell(value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_182, value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                local_t2p_l30_f4b3324412_185 = value_185
                                                                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_185)
                                                            value_187 = local_t2p_l30_f4b3324412_185
                                                            value_188 = _Cell(value_187)
                                                            _stmt_stack[-1].append(value_188)
                                                            value_189 = local_t2p_l28_fa5f01525c_172
                                                            value_190 = _Cell(value_189)
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = local_t2p_l29_4c5d1997b2_179
                                                            value_192 = _Cell(value_191)
                                                            _stmt_stack[-1].append(value_192)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_193 = local_t2p_l11_3de17e38ad_8.get()
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = _Cell(value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = _Cell(value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = local_t2p_l27_bbe1d21ecf_168
                                                                    value_198 = _Cell(value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_199 = _Cell("Object")
                                                                            _stmt_stack[-1].append(value_199)
                                                                            value_200 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_200)
                                                                            value_201 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_199, value_200)
                                                                            _stmt_stack[-1].append(value_201)
                                                                            local_t2p_l31_c45a39a612_201 = value_201
                                                                            _roots.scopes[-1].append(local_t2p_l31_c45a39a612_201)
                                                                        with _roots.heap.statement_context:
                                                                            value_203 = local_t2p_l31_c45a39a612_201
                                                                            value_204 = _Cell(value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = "getOwnPropertyDescriptor"
                                                                            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                                                                            _stmt_stack[-1].append(value_206)
                                                                            value_207 = _Cell(value_206)
                                                                            _stmt_stack[-1].append(value_207)
                                                                            value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_204, value_207)
                                                                            _stmt_stack[-1].append(value_208)
                                                                            local_t2p_l32_adacdc6612_208 = value_208
                                                                            _roots.scopes[-1].append(local_t2p_l32_adacdc6612_208)
                                                                        with _roots.heap.statement_context:
                                                                            value_210 = local_t2p_l31_c45a39a612_201
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = local_t2p_l32_adacdc6612_208
                                                                            value_213 = _Cell(value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_211, value_213)
                                                                            _stmt_stack[-1].append(value_214)
                                                                            local_t2p_l33_2273933e52_214 = value_214
                                                                            _roots.scopes[-1].append(local_t2p_l33_2273933e52_214)
                                                                        value_216 = local_t2p_l33_2273933e52_214
                                                                        value_217 = _Cell(value_216)
                                                                        _stmt_stack[-1].append(value_217)
                                                                        value_218 = local_t2p_l31_c45a39a612_201
                                                                        value_219 = _Cell(value_218)
                                                                        _stmt_stack[-1].append(value_219)
                                                                        value_220 = local_t2p_l32_adacdc6612_208
                                                                        value_221 = _Cell(value_220)
                                                                        _stmt_stack[-1].append(value_221)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_222 = local_t2p_l9_48b1474cb7_3.get()
                                                                                value_223 = _Cell(value_222)
                                                                                value_224 = local_t2p_l27_bbe1d21ecf_168
                                                                                value_225 = _Cell(value_224)
                                                                                value_226 = _Vector([value_223, value_225], 2)
                                                                                local_t2p_l34_ff37ecc8ca_226 = _roots.bind(_Cell(value_226))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_228 = _roots.keep(local_t2p_l34_ff37ecc8ca_226)
                                                                            value_229 = value_228
                                                                        value_230 = _Cell(value_229)
                                                                        _stmt_stack[-1].append(value_230)
                                                                        value_231 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_217, value_219, value_221, value_230)
                                                                        _stmt_stack[-1].append(value_231)
                                                                        value_232 = value_231
                                                                    value_233 = _Cell(value_232)
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = _roots.keep(_Vector([value_196, value_198, value_233], 3))
                                                                    local_t2p_l35_b2aa569bbd_234 = _roots.bind(_Cell(value_234))
                                                                value_236 = _roots.keep(local_t2p_l35_b2aa569bbd_234)
                                                                value_237 = value_236
                                                            value_238 = _Cell(value_237)
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_188, value_190, value_192, value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = value_239
                                            value_163()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_241():
                                                nonlocal local_t2p_l26_3953cfda15_156
                                                _stmt_stack.append([])
                                                try:
                                                    value_242 = local_t2p_l25_e68f9c066f_151.get()
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = _Cell(value_242)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = local_t2p_l26_3953cfda15_156
                                                    value_245 = value_244 + 1.0
                                                    value_246 = _Cell(value_245)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_243, value_246)
                                                    local_t2p_l26_3953cfda15_156 = value_247
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_241()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_159:
                                if value_159.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l36_817f2a98e4_247 = _roots.bind(_Cell(value_159.value))
                                        with _roots.heap.statement_context:
                                            value_249 = None
                                            try:
                                                try:
                                                    def value_251():
                                                        nonlocal local_t2p_l26_3953cfda15_156
                                                        with _roots.heap.statement_context:
                                                            value_252 = local_t2p_l25_e68f9c066f_151.get()
                                                            _stmt_stack[-1].append(value_252)
                                                            value_253 = _Cell(value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            value_254 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_253)
                                                    value_251()
                                                except _Thrown as value_250:
                                                    if value_250.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l37_91a9f6584d_254 = _roots.bind(_Cell(value_250.value))
                                                    else:
                                                        raise
                                            except BaseException as value_250:
                                                value_249 = value_250
                                            if not isinstance(value_249, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_249):
                                                        pass
                                                except BaseException as value_250:
                                                    value_249 = value_250
                                            if value_249 is not None:
                                                raise value_249
                                        _stmt_stack.append([])
                                        try:
                                            value_256 = local_t2p_l36_817f2a98e4_247.get()
                                            _stmt_stack[-1].append(value_256)
                                            raise _Thrown("_exception_e18b50ad06c684", value_256, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_159:
                            value_158 = value_159
                        if not isinstance(value_158, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_158):
                                    _stmt_stack.append([])
                                    try:
                                        value_257 = local_t2p_l25_e68f9c066f_151.get()
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = _Cell(value_257)
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_258)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_159:
                                value_158 = value_159
                        if value_158 is not None:
                            raise value_158
            _stmt_stack.append([])
            try:
                value_260 = local_t2p_l11_3de17e38ad_8.get()
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                _stmt_stack[-1].append(value_262)
                raise _Return(value_262)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_263)
                raise _Return(value_263)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3 = False
def fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, local_t2p_l130_57da4bd172_4, local_t2p_l131_8161343142_5):
    "Generated function: fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3"
    global _linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5b26a7a07153, unit_6411b0b63bec, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e747652a7159, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3 = True
    with state._heap.frame(state, (local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, local_t2p_l130_57da4bd172_4, local_t2p_l131_8161343142_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("defSite")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l132_5f21fb8a24_9 = value_9
                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("useSite")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l133_93c8fd8dd5_13 = value_13
                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("proxy")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l134_a802cd0be7_17 = value_17
                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l132_5f21fb8a24_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l129_56603719a4_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("symbols")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("shadow")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_22, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l135_096085a258_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l135_096085a258_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l135_096085a258_31
                    value_34 = value_33.tag
                    value_35 = value_34 == 0
                    value_36 = value_35
                    if not value_35:
                        value_37 = local_t2p_l135_096085a258_31
                        value_38 = value_37.tag
                        value_39 = value_38 == 1
                        value_36 = value_39
                    if value_36:
                        value_41 = local_t2p_l129_56603719a4_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_40 = value_41
                    else:
                        value_42 = local_t2p_l135_096085a258_31
                        value_40 = value_42
                    value_43 = _roots.keep(value_40)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l133_93c8fd8dd5_13
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l129_56603719a4_3.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("symbols")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("shadow")
                _stmt_stack[-1].append(value_55)
                value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_49, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = _Cell("Object")
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_62, value_63)
                            _stmt_stack[-1].append(value_64)
                            local_t2p_l136_ae846fa7aa_64 = value_64
                            _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_66 = local_t2p_l136_ae846fa7aa_64
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = "getPrototypeOf"
                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                            _stmt_stack[-1].append(value_71)
                            local_t2p_l137_81d478ef98_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l137_81d478ef98_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l136_ae846fa7aa_64
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l137_81d478ef98_71
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                            _stmt_stack[-1].append(value_77)
                            local_t2p_l138_ca7e7b6362_77 = value_77
                            _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_77)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_79 = local_t2p_l138_ca7e7b6362_77
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l136_ae846fa7aa_64
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l137_81d478ef98_71
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        with _roots.heap.scope_context:
                            try:
                                value_85 = local_t2p_l129_56603719a4_3.get()
                                value_86 = _Cell(value_85)
                                value_87 = _Vector([value_86], 1)
                                local_t2p_l139_5521bc3a57_87 = _roots.bind(_Cell(value_87))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_89 = _roots.keep(local_t2p_l139_5521bc3a57_87)
                            value_90 = value_89
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = value_92
                    value_61 = value_93
                else:
                    value_94 = local_t2p_l129_56603719a4_3.get()
                    _stmt_stack[-1].append(value_94)
                    value_61 = value_94
                value_95 = _Cell(value_61)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l134_a802cd0be7_17
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("Proxy")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(True)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_99, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l130_57da4bd172_4.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_105 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_105)
                                local_t2p_l140_e536a2cffc_105 = value_105
                                _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_105)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_107 = local_t2p_l140_e536a2cffc_105
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("get")
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell("get")
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(3.0)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell("")
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(False)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(True)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l129_56603719a4_3.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l131_8161343142_5.get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l132_5f21fb8a24_9
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l133_93c8fd8dd5_13
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                def value_123(capture0, capture1, capture2, capture3):
                                    def invoke(argument4, argument5, argument6, argument7):
                                        return unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                    def clone():
                                        value_124 = capture0.get()
                                        value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                        value_126 = _Cell(value_125)
                                        value_127 = capture1.get()
                                        value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                                        value_129 = _Cell(value_128)
                                        value_130 = capture2.get()
                                        value_131 = _Cell(value_130)
                                        value_132 = capture3.get()
                                        value_133 = _Cell(value_132)
                                        return value_123(value_126, value_129, value_131, value_133)
                                    return _Function(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9, invoke, clone, state._function_code(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9), (state, capture0, capture1, capture2, capture3,))
                                value_134 = _roots.keep(value_123(value_116, value_118, value_120, value_122))
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_110, value_111, value_112, value_113, value_114, value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_108, value_109, value_137)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_139 = local_t2p_l140_e536a2cffc_105
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell("set")
                                _stmt_stack[-1].append(value_141)
                                value_142 = _Cell("set")
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(4.0)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("")
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(False)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(True)
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l129_56603719a4_3.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = local_t2p_l131_8161343142_5.get()
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = local_t2p_l133_93c8fd8dd5_13
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                def value_153(capture0, capture1, capture2):
                                    def invoke(argument3, argument4, argument5, argument6):
                                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_154 = capture0.get()
                                        value_155 = _storage._copy_e18b50ad06c684(value_154, True)
                                        value_156 = _Cell(value_155)
                                        value_157 = capture1.get()
                                        value_158 = _storage._copy_e18b50ad06c684(value_157, True)
                                        value_159 = _Cell(value_158)
                                        value_160 = capture2.get()
                                        value_161 = _Cell(value_160)
                                        return value_153(value_156, value_159, value_161)
                                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c), (state, capture0, capture1, capture2,))
                                value_162 = _roots.keep(value_153(value_148, value_150, value_152))
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_142, value_143, value_144, value_145, value_146, value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_140, value_141, value_165)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_167 = local_t2p_l140_e536a2cffc_105
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell("apply")
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell("apply")
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(3.0)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("")
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(False)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(True)
                                _stmt_stack[-1].append(value_174)
                                value_175 = local_t2p_l131_8161343142_5.get()
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = local_t2p_l133_93c8fd8dd5_13
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = local_t2p_l134_a802cd0be7_17
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                def value_181(capture0, capture1, capture2):
                                    def invoke(argument3, argument4, argument5, argument6):
                                        return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_182 = capture0.get()
                                        value_183 = _storage._copy_e18b50ad06c684(value_182, True)
                                        value_184 = _Cell(value_183)
                                        value_185 = capture1.get()
                                        value_186 = _Cell(value_185)
                                        value_187 = capture2.get()
                                        value_188 = _Cell(value_187)
                                        return value_181(value_184, value_186, value_188)
                                    return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111), (state, capture0, capture1, capture2,))
                                value_189 = _roots.keep(value_181(value_176, value_178, value_180))
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_170, value_171, value_172, value_173, value_174, value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_168, value_169, value_192)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_194 = local_t2p_l140_e536a2cffc_105
                            value_195 = value_194
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _roots.keep(_Vector([value_104, value_196], 2))
                        local_t2p_l141_870182163f_197 = _roots.bind(_Cell(value_197))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_199 = _roots.keep(local_t2p_l141_870182163f_197)
                    value_200 = value_199
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_102, value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_203)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_205 = local_t2p_l134_a802cd0be7_17
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206)
                _stmt_stack[-1].append(value_207)
                _roots.operands[0].append(value_207)
                return value_207
            except (_Return, _Thrown) as _stmt_error:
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
                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_208)
                return value_208
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44 = False
def fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44(state, local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44 = True
    with state._heap.frame(state, (local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l364_986e6144f4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("map")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("size")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246(state, local_t2p_l401_708029a851_0, local_t2p_l402_f15f260e94_1, local_t2p_l403_6b35d8057f_2):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246, unit_c5fed1039dd5, unit_e747652a7159
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246 = True
    with state._heap.frame(state, (local_t2p_l401_708029a851_0, local_t2p_l402_f15f260e94_1, local_t2p_l403_6b35d8057f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l401_708029a851_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l402_f15f260e94_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l403_6b35d8057f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea = False
def fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea, unit_b350aa6fa179
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_5 as unit_b350aa6fa179
        _linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea = True
    with state._heap.frame(state, (local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l458_738c2d6f83_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l459_f025a8fe43_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l461_2459c399db_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, unit_309c3ac679f3, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193 = True
    with state._heap.frame(state, (local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l531_fc838e851f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l533_ecda6dd5e5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l530_ba9203539e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l533_ecda6dd5e5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l533_ecda6dd5e5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l533_ecda6dd5e5_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff = False
def fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44, unit_8bbb157562b1, unit_d0abf5c1cfe2
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_utils_ts:11094")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("buildOuterStack")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8, invoke, clone, state._function_code(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8), (state, ))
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5, unit_5b26a7a07153, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_utils_ts:11505")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("normalizeServiceName")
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
                        return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c), (state, ))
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
