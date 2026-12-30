# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21, unit_17c2fe8cd71e, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_621a3ceec29a, unit_633a2436f9b6, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21 = True
    with state._heap.frame(state, (local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("name")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l201_6cec617665_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("error")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l202_29620d5fd4_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("vendor_cordis_src_reflect_ts:4118")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                def value_22():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_22()
                    return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_16, value_17, value_18, value_19, value_20, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l199_7c77063e68_5.get()
                        value_30 = _Cell(value_29)
                        value_31 = _Vector([value_30], 1)
                        local_t2p_l203_4e0e49947a_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l203_4e0e49947a_31)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_26, value_28, value_35, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                if value_40:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_41 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(True)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l204_5d2babe075_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l204_5d2babe075_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l204_5d2babe075_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = "get"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                                _stmt_stack[-1].append(value_50)
                                local_t2p_l205_1523613f66_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l205_1523613f66_50)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l204_5d2babe075_43
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l205_1523613f66_50
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l206_5d7f623191_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l206_5d7f623191_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = local_t2p_l206_5d7f623191_56
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l204_5d2babe075_43
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l205_1523613f66_50
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            with _roots.heap.scope_context:
                                try:
                                    value_64 = local_t2p_l198_da5bf2b888_4.get()
                                    value_65 = _Cell(value_64)
                                    value_66 = local_t2p_l199_7c77063e68_5.get()
                                    value_67 = _Cell(value_66)
                                    value_68 = local_t2p_l200_41909c15b8_6.get()
                                    value_69 = _Cell(value_68)
                                    value_70 = _Vector([value_65, value_67, value_69], 3)
                                    local_t2p_l207_f203ca8f52_70 = _roots.bind(_Cell(value_70))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_72 = _roots.keep(local_t2p_l207_f203ca8f52_70)
                                value_73 = value_72
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = value_75
                        raise _Return(value_76)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(True)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l208_22c452a454_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l208_22c452a454_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l208_22c452a454_79
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = "has"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_82, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l209_724b6680cc_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l209_724b6680cc_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l208_22c452a454_79
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l209_724b6680cc_86
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_89, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l210_0f00f135c2_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_92)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = local_t2p_l210_0f00f135c2_92
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = local_t2p_l208_22c452a454_79
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l209_724b6680cc_86
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    with _roots.heap.scope_context:
                        try:
                            value_100 = local_t2p_l198_da5bf2b888_4.get()
                            value_101 = _Cell(value_100)
                            value_102 = local_t2p_l199_7c77063e68_5.get()
                            value_103 = _Cell(value_102)
                            value_104 = _Vector([value_101, value_103], 2)
                            local_t2p_l211_804722c2e7_104 = _roots.bind(_Cell(value_104))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_106 = _roots.keep(local_t2p_l211_804722c2e7_104)
                        value_107 = value_106
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_95, value_97, value_99, value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                if value_112:
                    _stmt_stack.append([])
                    try:
                        value_113 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell("getTraceable")
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("getTraceable")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_114, value_115, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l200_41909c15b8_6.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_123 = _Cell("Reflect")
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(True)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_123, value_124)
                                        _stmt_stack[-1].append(value_125)
                                        local_t2p_l212_c44a312e45_125 = value_125
                                        _roots.scopes[-1].append(local_t2p_l212_c44a312e45_125)
                                    with _roots.heap.statement_context:
                                        value_127 = local_t2p_l212_c44a312e45_125
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = "get"
                                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_128, value_131)
                                        _stmt_stack[-1].append(value_132)
                                        local_t2p_l213_82c75efeee_132 = value_132
                                        _roots.scopes[-1].append(local_t2p_l213_82c75efeee_132)
                                    with _roots.heap.statement_context:
                                        value_134 = local_t2p_l212_c44a312e45_125
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = local_t2p_l213_82c75efeee_132
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_135, value_137)
                                        _stmt_stack[-1].append(value_138)
                                        local_t2p_l214_0cab2ba1c0_138 = value_138
                                        _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_138)
                                    value_140 = local_t2p_l214_0cab2ba1c0_138
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = local_t2p_l212_c44a312e45_125
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = local_t2p_l213_82c75efeee_132
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_146 = local_t2p_l198_da5bf2b888_4.get()
                                            value_147 = _Cell(value_146)
                                            value_148 = local_t2p_l199_7c77063e68_5.get()
                                            value_149 = _Cell(value_148)
                                            value_150 = local_t2p_l200_41909c15b8_6.get()
                                            value_151 = _Cell(value_150)
                                            value_152 = _Vector([value_147, value_149, value_151], 3)
                                            local_t2p_l215_d22d0faa12_152 = _roots.bind(_Cell(value_152))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_154 = _roots.keep(local_t2p_l215_d22d0faa12_152)
                                        value_155 = value_154
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_141, value_143, value_145, value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = value_157
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = _roots.keep(_Vector([value_122, value_159], 2))
                                local_t2p_l216_8c17a7d239_160 = _roots.bind(_Cell(value_160))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_162 = _roots.keep(local_t2p_l216_8c17a7d239_160)
                            value_163 = value_162
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("getTraceable")
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(True)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_164, value_165, value_166)
                        _stmt_stack[-1].append(value_167)
                        raise _Return(value_167)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_168 = local_t2p_l201_6cec617665_10.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_173)
                value_174 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_171, value_172, value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                with _roots.heap.scope_context:
                    try:
                        value_178 = local_t2p_l199_7c77063e68_5.get()
                        value_179 = _Cell(value_178)
                        value_180 = _Vector([value_179], 1)
                        local_t2p_l217_b4ca42f6f8_180 = _roots.bind(_Cell(value_180))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_182 = _roots.keep(local_t2p_l217_b4ca42f6f8_180)
                    value_183 = value_182
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(True)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_175, value_177, value_184, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_169, value_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l202_29620d5fd4_14.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("vendor_cordis_src_reflect_ts:3809")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("createAccessError")
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(1.0)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("")
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(True)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(True)
                _stmt_stack[-1].append(value_197)
                def value_198():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_198()
                    return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c), (state, ))
                value_199 = _roots.keep(value_198())
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_192, value_193, value_194, value_195, value_196, value_197, value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_205 = "cannot get property \""
                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = local_t2p_l201_6cec617665_10.get()
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = "\" without inject"
                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_213, value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_207, value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _roots.keep(_Vector([value_220], 1))
                        local_t2p_l218_d0778f7314_221 = _roots.bind(_Cell(value_221))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_223 = _roots.keep(local_t2p_l218_d0778f7314_221)
                    value_224 = value_223
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("createAccessError")
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(True)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_202, value_204, value_225, value_226, value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_229)
            except (_Return, _Thrown) as _stmt_error:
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
                value_231 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_233 = _Cell("def")
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(False)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_233, value_234)
                                _stmt_stack[-1].append(value_235)
                                local_t2p_l219_02df5149c4_235 = _roots.bind(_Cell(value_235))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_237 = _Cell("defSite")
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell(False)
                                _stmt_stack[-1].append(value_238)
                                value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_237, value_238)
                                _stmt_stack[-1].append(value_239)
                                local_t2p_l220_e44eb8cb0e_239 = value_239
                                _roots.scopes[-1].append(local_t2p_l220_e44eb8cb0e_239)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_241 = local_t2p_l219_02df5149c4_235.get()
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                value_243 = local_t2p_l198_da5bf2b888_4.get()
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell(value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell("reflect")
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_244, value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = _Cell("props")
                                _stmt_stack[-1].append(value_248)
                                value_249 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_247, value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = _Cell(value_249)
                                _stmt_stack[-1].append(value_250)
                                value_251 = local_t2p_l201_6cec617665_10.get()
                                _stmt_stack[-1].append(value_251)
                                value_252 = _Cell(value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_250, value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_242, value_256)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_258 = local_t2p_l219_02df5149c4_235.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                                        _stmt_stack[-1].append(value_260)
                                        local_t2p_l221_d6c300ab65_260 = value_260
                                        _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_260)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_262 = local_t2p_l221_d6c300ab65_260
                                    value_263 = value_262.tag
                                    value_264 = value_263 == 0
                                    value_265 = value_264
                                    if not value_264:
                                        value_266 = local_t2p_l221_d6c300ab65_260
                                        value_267 = value_266.tag
                                        value_268 = value_267 == 1
                                        value_265 = value_268
                                    if value_265:
                                        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_270)
                                        value_269 = value_270
                                    else:
                                        value_271 = local_t2p_l221_d6c300ab65_260
                                        value_272 = _Cell(value_271)
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = _Cell("type")
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_272, value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_269 = value_274
                                    value_275 = _roots.keep(value_269)
                                value_276 = _Cell(value_275)
                                _stmt_stack[-1].append(value_276)
                                value_277 = "accessor"
                                value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_276, value_279)
                                value_281 = value_280
                                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_281,))
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_283)
                                if value_284:
                                    with _roots.heap.statement_context:
                                        def value_285():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_286 = local_t2p_l219_02df5149c4_235.get()
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = _Cell(value_286)
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = _Cell(value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = _Cell("get")
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_289, value_290)
                                                    _stmt_stack[-1].append(value_291)
                                                    local_t2p_l222_6f0d581dde_291 = value_291
                                                    _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_291)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_293 = local_t2p_l222_6f0d581dde_291
                                                    value_294 = _Cell(value_293)
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = "call"
                                                    value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                                    _stmt_stack[-1].append(value_296)
                                                    value_297 = _Cell(value_296)
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_294, value_297)
                                                    _stmt_stack[-1].append(value_298)
                                                    local_t2p_l223_5ab93ccfa9_298 = value_298
                                                    _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_298)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_300 = local_t2p_l222_6f0d581dde_291
                                                    value_301 = _Cell(value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = local_t2p_l223_5ab93ccfa9_298
                                                    value_303 = _Cell(value_302)
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_301, value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    local_t2p_l224_cf6aece5de_304 = value_304
                                                    _roots.scopes[-1].append(local_t2p_l224_cf6aece5de_304)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_306 = local_t2p_l224_cf6aece5de_304
                                                value_307 = _Cell(value_306)
                                                _stmt_stack[-1].append(value_307)
                                                value_308 = local_t2p_l222_6f0d581dde_291
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = local_t2p_l223_5ab93ccfa9_298
                                                value_311 = _Cell(value_310)
                                                _stmt_stack[-1].append(value_311)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_312 = local_t2p_l200_41909c15b8_6.get()
                                                        _stmt_stack[-1].append(value_312)
                                                        value_313 = _Cell(value_312)
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = local_t2p_l200_41909c15b8_6.get()
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = _Cell(value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell(value_316)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_317, value_318, value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = _Cell(value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell("receiver")
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_321, value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = _Cell(value_323)
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_315, value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = _Cell(value_325)
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = local_t2p_l202_29620d5fd4_14.get()
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell(value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = _Cell(value_329)
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = _roots.keep(_Vector([value_313, value_326, value_330], 3))
                                                        local_t2p_l225_a8efe57cb0_331 = _roots.bind(_Cell(value_331))
                                                    value_333 = _roots.keep(local_t2p_l225_a8efe57cb0_331)
                                                    value_334 = value_333
                                                value_335 = _Cell(value_334)
                                                _stmt_stack[-1].append(value_335)
                                                value_336 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_307, value_309, value_311, value_335)
                                                _stmt_stack[-1].append(value_336)
                                                value_337 = value_336
                                            return value_337
                                        value_338 = _roots.keep(value_285())
                                        raise _Return(value_338)
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_339 = local_t2p_l220_e44eb8cb0e_239
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_341 = local_t2p_l200_41909c15b8_6.get()
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = _Cell(value_341)
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = _Cell(value_343)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_344, value_345, value_346)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = _Cell(value_347)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell("shadow")
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_348, value_349)
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_342, value_351)
                                        _stmt_stack[-1].append(value_352)
                                        local_t2p_l226_6c9e9c148d_352 = value_352
                                        _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_352)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_354 = local_t2p_l226_6c9e9c148d_352
                                    value_355 = value_354.tag
                                    value_356 = value_355 == 0
                                    value_357 = value_356
                                    if not value_356:
                                        value_358 = local_t2p_l226_6c9e9c148d_352
                                        value_359 = value_358.tag
                                        value_360 = value_359 == 1
                                        value_357 = value_360
                                    if value_357:
                                        value_362 = local_t2p_l200_41909c15b8_6.get()
                                        _stmt_stack[-1].append(value_362)
                                        value_361 = value_362
                                    else:
                                        value_363 = local_t2p_l226_6c9e9c148d_352
                                        value_361 = value_363
                                    value_364 = _roots.keep(value_361)
                                value_365 = _Cell(value_364)
                                _stmt_stack[-1].append(value_365)
                                value_366 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_340, value_365)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_367 = local_t2p_l220_e44eb8cb0e_239
                                value_368 = _Cell(value_367)
                                _stmt_stack[-1].append(value_368)
                                value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                                _stmt_stack[-1].append(value_369)
                                value_370 = _Cell(value_369)
                                _stmt_stack[-1].append(value_370)
                                value_371 = _Cell("fiber")
                                _stmt_stack[-1].append(value_371)
                                value_372 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_370, value_371)
                                _stmt_stack[-1].append(value_372)
                                value_373 = _Cell(value_372)
                                _stmt_stack[-1].append(value_373)
                                value_374 = _Cell("runtime")
                                _stmt_stack[-1].append(value_374)
                                value_375 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_373, value_374)
                                _stmt_stack[-1].append(value_375)
                                value_376 = _Cell(value_375)
                                _stmt_stack[-1].append(value_376)
                                value_377 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_376)
                                value_378 = not (value_377)
                                value_379 = value_378
                                value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_379,))
                                _stmt_stack[-1].append(value_380)
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_381)
                                if value_382:
                                    with _roots.heap.statement_context:
                                        def value_383():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_384 = local_t2p_l200_41909c15b8_6.get()
                                                    _stmt_stack[-1].append(value_384)
                                                    value_385 = _Cell(value_384)
                                                    _stmt_stack[-1].append(value_385)
                                                    value_386 = _Cell("reflect")
                                                    _stmt_stack[-1].append(value_386)
                                                    value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_385, value_386)
                                                    _stmt_stack[-1].append(value_387)
                                                    local_t2p_l227_2d4d13c241_387 = value_387
                                                    _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_387)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_389 = local_t2p_l227_2d4d13c241_387
                                                    value_390 = _Cell(value_389)
                                                    _stmt_stack[-1].append(value_390)
                                                    value_391 = "get"
                                                    value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
                                                    _stmt_stack[-1].append(value_392)
                                                    value_393 = _Cell(value_392)
                                                    _stmt_stack[-1].append(value_393)
                                                    value_394 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_390, value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    local_t2p_l228_6a7fb1bc94_394 = value_394
                                                    _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_394)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_396 = local_t2p_l227_2d4d13c241_387
                                                    value_397 = _Cell(value_396)
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = local_t2p_l228_6a7fb1bc94_394
                                                    value_399 = _Cell(value_398)
                                                    _stmt_stack[-1].append(value_399)
                                                    value_400 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_397, value_399)
                                                    _stmt_stack[-1].append(value_400)
                                                    local_t2p_l229_5aaa784563_400 = value_400
                                                    _roots.scopes[-1].append(local_t2p_l229_5aaa784563_400)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_402 = local_t2p_l229_5aaa784563_400
                                                value_403 = _Cell(value_402)
                                                _stmt_stack[-1].append(value_403)
                                                value_404 = local_t2p_l227_2d4d13c241_387
                                                value_405 = _Cell(value_404)
                                                _stmt_stack[-1].append(value_405)
                                                value_406 = local_t2p_l228_6a7fb1bc94_394
                                                value_407 = _Cell(value_406)
                                                _stmt_stack[-1].append(value_407)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_408 = local_t2p_l201_6cec617665_10.get()
                                                        _stmt_stack[-1].append(value_408)
                                                        value_409 = _Cell(value_408)
                                                        _stmt_stack[-1].append(value_409)
                                                        value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409)
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = _Cell(value_410)
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = False
                                                        value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_412,))
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = _Cell(value_413)
                                                        _stmt_stack[-1].append(value_414)
                                                        value_415 = _roots.keep(_Vector([value_411, value_414], 2))
                                                        local_t2p_l230_8e22a7c75d_415 = _roots.bind(_Cell(value_415))
                                                    value_417 = _roots.keep(local_t2p_l230_8e22a7c75d_415)
                                                    value_418 = value_417
                                                value_419 = _Cell(value_418)
                                                _stmt_stack[-1].append(value_419)
                                                value_420 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_403, value_405, value_407, value_419)
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = value_420
                                            return value_421
                                        value_422 = _roots.keep(value_383())
                                        raise _Return(value_422)
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_423 = local_t2p_l200_41909c15b8_6.get()
                                        _stmt_stack[-1].append(value_423)
                                        value_424 = _Cell(value_423)
                                        _stmt_stack[-1].append(value_424)
                                        value_425 = _Cell("events")
                                        _stmt_stack[-1].append(value_425)
                                        value_426 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_424, value_425)
                                        _stmt_stack[-1].append(value_426)
                                        local_t2p_l231_a364d5672e_426 = value_426
                                        _roots.scopes[-1].append(local_t2p_l231_a364d5672e_426)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_428 = local_t2p_l231_a364d5672e_426
                                        value_429 = _Cell(value_428)
                                        _stmt_stack[-1].append(value_429)
                                        value_430 = "waterfall"
                                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                                        _stmt_stack[-1].append(value_431)
                                        value_432 = _Cell(value_431)
                                        _stmt_stack[-1].append(value_432)
                                        value_433 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_429, value_432)
                                        _stmt_stack[-1].append(value_433)
                                        local_t2p_l232_30d45adcf1_433 = value_433
                                        _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_433)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_435 = local_t2p_l231_a364d5672e_426
                                        value_436 = _Cell(value_435)
                                        _stmt_stack[-1].append(value_436)
                                        value_437 = local_t2p_l232_30d45adcf1_433
                                        value_438 = _Cell(value_437)
                                        _stmt_stack[-1].append(value_438)
                                        value_439 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_436, value_438)
                                        _stmt_stack[-1].append(value_439)
                                        local_t2p_l233_e0ea624ee3_439 = value_439
                                        _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_439)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_441 = local_t2p_l233_e0ea624ee3_439
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = local_t2p_l231_a364d5672e_426
                                    value_444 = _Cell(value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = local_t2p_l232_30d45adcf1_433
                                    value_446 = _Cell(value_445)
                                    _stmt_stack[-1].append(value_446)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_447 = "internal/get"
                                            value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_447,))
                                            _stmt_stack[-1].append(value_448)
                                            value_449 = _Cell(value_448)
                                            _stmt_stack[-1].append(value_449)
                                            value_450 = local_t2p_l200_41909c15b8_6.get()
                                            _stmt_stack[-1].append(value_450)
                                            value_451 = _Cell(value_450)
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = local_t2p_l201_6cec617665_10.get()
                                            _stmt_stack[-1].append(value_452)
                                            value_453 = _Cell(value_452)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_453)
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = _Cell(value_454)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = local_t2p_l202_29620d5fd4_14.get()
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = _Cell(value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_457)
                                            _stmt_stack[-1].append(value_458)
                                            value_459 = _Cell(value_458)
                                            _stmt_stack[-1].append(value_459)
                                            value_460 = _Cell("")
                                            _stmt_stack[-1].append(value_460)
                                            value_461 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = _Cell("")
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = _Cell(False)
                                            _stmt_stack[-1].append(value_463)
                                            value_464 = _Cell(True)
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = local_t2p_l194_cfeac37c04_0.get()
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = _Cell(value_465)
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = local_t2p_l200_41909c15b8_6.get()
                                            _stmt_stack[-1].append(value_467)
                                            value_468 = _Cell(value_467)
                                            _stmt_stack[-1].append(value_468)
                                            value_469 = local_t2p_l201_6cec617665_10.get()
                                            _stmt_stack[-1].append(value_469)
                                            value_470 = _Cell(value_469)
                                            _stmt_stack[-1].append(value_470)
                                            value_471 = local_t2p_l202_29620d5fd4_14.get()
                                            _stmt_stack[-1].append(value_471)
                                            value_472 = _Cell(value_471)
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = local_t2p_l220_e44eb8cb0e_239
                                            value_474 = _Cell(value_473)
                                            _stmt_stack[-1].append(value_474)
                                            def value_475(capture0, capture1, capture2, capture3, capture4):
                                                def invoke(argument5, argument6, argument7, argument8):
                                                    return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                                def clone():
                                                    value_476 = capture0.get()
                                                    value_477 = _Cell(value_476)
                                                    value_478 = capture1.get()
                                                    value_479 = _storage._copy_e18b50ad06c684(value_478, True)
                                                    value_480 = _Cell(value_479)
                                                    value_481 = capture2.get()
                                                    value_482 = _Cell(value_481)
                                                    value_483 = capture3.get()
                                                    value_484 = _Cell(value_483)
                                                    value_485 = capture4.get()
                                                    value_486 = _Cell(value_485)
                                                    return value_475(value_477, value_480, value_482, value_484, value_486)
                                                return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774), (state, capture0, capture1, capture2, capture3, capture4,))
                                            value_487 = _roots.keep(value_475(value_466, value_468, value_470, value_472, value_474))
                                            value_488 = _Cell(value_487)
                                            _stmt_stack[-1].append(value_488)
                                            value_489 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_460, value_461, value_462, value_463, value_464, value_488)
                                            _stmt_stack[-1].append(value_489)
                                            value_490 = _Cell(value_489)
                                            _stmt_stack[-1].append(value_490)
                                            value_491 = _roots.keep(_Vector([value_449, value_451, value_455, value_459, value_490], 5))
                                            local_t2p_l234_99f8724dff_491 = _roots.bind(_Cell(value_491))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_493 = _roots.keep(local_t2p_l234_99f8724dff_491)
                                        value_494 = value_493
                                    value_495 = _Cell(value_494)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_442, value_444, value_446, value_495)
                                    _stmt_stack[-1].append(value_496)
                                    value_497 = value_496
                                raise _Return(value_497)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_232:
                        if value_232.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l235_26c22d455c_497 = _roots.bind(_Cell(value_232.value))
                                _stmt_stack.append([])
                                try:
                                    value_499 = local_t2p_l235_26c22d455c_497.get()
                                    _stmt_stack[-1].append(value_499)
                                    value_500 = _Cell(value_499)
                                    _stmt_stack[-1].append(value_500)
                                    value_501 = local_t2p_l202_29620d5fd4_14.get()
                                    _stmt_stack[-1].append(value_501)
                                    value_502 = _Cell(value_501)
                                    _stmt_stack[-1].append(value_502)
                                    value_503 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_502)
                                    _stmt_stack[-1].append(value_503)
                                    value_504 = _Cell(value_503)
                                    _stmt_stack[-1].append(value_504)
                                    value_505 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_500, value_504)
                                    value_506 = value_505
                                    value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_506,))
                                    _stmt_stack[-1].append(value_507)
                                    value_508 = _Cell(value_507)
                                    _stmt_stack[-1].append(value_508)
                                    value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_508)
                                    if value_509:
                                        value_511 = _Cell("vendor_cordis_src_reflect_ts:3470")
                                        _stmt_stack[-1].append(value_511)
                                        value_512 = _Cell("enhanceAccessError")
                                        _stmt_stack[-1].append(value_512)
                                        value_513 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_513)
                                        value_514 = _Cell("")
                                        _stmt_stack[-1].append(value_514)
                                        value_515 = _Cell(True)
                                        _stmt_stack[-1].append(value_515)
                                        value_516 = _Cell(True)
                                        _stmt_stack[-1].append(value_516)
                                        def value_517():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_517()
                                            return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b), (state, ))
                                        value_518 = _roots.keep(value_517())
                                        value_519 = _Cell(value_518)
                                        _stmt_stack[-1].append(value_519)
                                        value_520 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_511, value_512, value_513, value_514, value_515, value_516, value_519)
                                        _stmt_stack[-1].append(value_520)
                                        value_521 = _Cell(value_520)
                                        _stmt_stack[-1].append(value_521)
                                        value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_522)
                                        value_523 = _Cell(value_522)
                                        _stmt_stack[-1].append(value_523)
                                        def value_524():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_525 = local_t2p_l235_26c22d455c_497.get()
                                                    value_526 = _Cell(value_525)
                                                    value_527 = _Vector([value_526], 1)
                                                    local_t2p_l236_fe30b3e5b5_527 = _roots.bind(_Cell(value_527))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_529 = _roots.keep(local_t2p_l236_fe30b3e5b5_527)
                                                value_530 = value_529
                                            return value_530
                                        value_531 = _roots.keep(value_524())
                                        value_532 = _Cell(value_531)
                                        _stmt_stack[-1].append(value_532)
                                        value_533 = _Cell("enhanceAccessError")
                                        _stmt_stack[-1].append(value_533)
                                        value_534 = _Cell(True)
                                        _stmt_stack[-1].append(value_534)
                                        value_535 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_521, value_523, value_532, value_533, value_534)
                                        _stmt_stack[-1].append(value_535)
                                        value_510 = value_535
                                    else:
                                        value_536 = local_t2p_l235_26c22d455c_497.get()
                                        _stmt_stack[-1].append(value_536)
                                        value_510 = value_536
                                    raise _Thrown("_exception_e18b50ad06c684", value_510, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_232:
                    value_231 = value_232
                if not isinstance(value_231, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_231):
                            pass
                    except BaseException as value_232:
                        value_231 = value_232
                if value_231 is not None:
                    raise value_231
            _stmt_stack.append([])
            try:
                value_537 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_537)
                raise _Return(value_537)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0, unit_abed5a0c2429, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0 = True
    with state._heap.frame(state, (local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l349_5e2d6d5316_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l350_8dda48208b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l351_b2d5fd1391_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l351_b2d5fd1391_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf(state, local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1, local_t2p_l414_2e85eb511f_2, local_t2p_l415_301f0c8f2d_3, local_t2p_l416_80449e707c_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf, unit_486a33170457, unit_4d89f1d7a209, unit_7e146a847f0c, unit_9cf40e83cb9a, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf = True
    with state._heap.frame(state, (local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1, local_t2p_l414_2e85eb511f_2, local_t2p_l415_301f0c8f2d_3, local_t2p_l416_80449e707c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l416_80449e707c_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Promise")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(1.0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l415_301f0c8f2d_3.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l414_2e85eb511f_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture1.get()
                                value_25 = _Cell(value_24)
                                return value_21(value_23, value_25)
                            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d), (state, capture0, capture1,))
                        value_26 = _roots.keep(value_21(value_18, value_20))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_12, value_13, value_14, value_15, value_16, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l417_d86c330bbb_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l417_d86c330bbb_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_11, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l416_80449e707c_4.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l412_d6f2a82f83_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l413_db0194291d_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l414_2e85eb511f_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l415_301f0c8f2d_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture3.get()
                        value_57 = _Cell(value_56)
                        return value_48(value_51, value_53, value_55, value_57)
                    return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad), (state, capture0, capture1, capture2, capture3,))
                value_58 = _roots.keep(value_48(value_41, value_43, value_45, value_47))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, local_t2p_l439_3c123da189_2, local_t2p_l440_8d797c0d3a_3, local_t2p_l441_8510a59661_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065, unit_0318d9b8e7b9, unit_17c2fe8cd71e, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065 = True
    with state._heap.frame(state, (local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, local_t2p_l439_3c123da189_2, local_t2p_l440_8d797c0d3a_3, local_t2p_l441_8510a59661_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l441_8510a59661_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l441_8510a59661_4.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l437_889804e607_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l438_aa2616c465_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l439_3c123da189_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l440_8d797c0d3a_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture1.get()
                                value_26 = _Cell(value_25)
                                value_27 = capture2.get()
                                value_28 = _Cell(value_27)
                                value_29 = capture3.get()
                                value_30 = _Cell(value_29)
                                return value_21(value_24, value_26, value_28, value_30)
                            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163), (state, capture0, capture1, capture2, capture3,))
                        value_31 = _roots.keep(value_21(value_14, value_16, value_18, value_20))
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l441_8510a59661_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l437_889804e607_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l438_aa2616c465_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l439_3c123da189_2.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l440_8d797c0d3a_3.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        def value_44(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_45 = capture0.get()
                                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                value_52 = capture3.get()
                                value_53 = _Cell(value_52)
                                return value_44(value_47, value_49, value_51, value_53)
                            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372), (state, capture0, capture1, capture2, capture3,))
                        value_54 = _roots.keep(value_44(value_37, value_39, value_41, value_43))
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_55)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f, unit_238e0cd6cc14, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f = True
    with state._heap.frame(state, (local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l452_bb5b1c697e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l457_5c93c63624_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l458_738c2d6f83_11 = value_11
                _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l458_738c2d6f83_11
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l452_bb5b1c697e_0.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l453_89415d9cf4_1.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l454_5c168e2a85_2.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l455_0676711305_3.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            def value_25(capture0, capture1, capture2, capture3):
                                def invoke(argument4):
                                    return unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                                    value_28 = _Cell(value_27)
                                    value_29 = capture1.get()
                                    value_30 = _Cell(value_29)
                                    value_31 = capture2.get()
                                    value_32 = _Cell(value_31)
                                    value_33 = capture3.get()
                                    value_34 = _Cell(value_33)
                                    return value_25(value_28, value_30, value_32, value_34)
                                return _Function(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905, invoke, clone, state._function_code(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905), (state, capture0, capture1, capture2, capture3,))
                            value_35 = _roots.keep(value_25(value_18, value_20, value_22, value_24))
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_36)
                            _stmt_stack[-1].append(value_37)
                            raise _Return(value_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l459_f025a8fe43_37 = _roots.bind(_Cell(value_14.value))
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l458_738c2d6f83_11
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l459_f025a8fe43_37.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_40, value_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l458_738c2d6f83_11
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    raise _Return(value_46)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c(state, local_t2p_l944_216d3a158f_0, local_t2p_l945_8ae1cd3c16_1, local_t2p_l946_98d75d0a2a_2, local_t2p_l947_dfaeb78d22_3, local_t2p_l948_6a49b6293e_4, local_t2p_l949_8b2ab5495f_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c = True
    with state._heap.frame(state, (local_t2p_l944_216d3a158f_0, local_t2p_l945_8ae1cd3c16_1, local_t2p_l946_98d75d0a2a_2, local_t2p_l947_dfaeb78d22_3, local_t2p_l948_6a49b6293e_4, local_t2p_l949_8b2ab5495f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l945_8ae1cd3c16_1.get()
                        local_t2p_l950_7de07bd2bf_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l950_7de07bd2bf_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l950_7de07bd2bf_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "trace"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l951_11288e5c97_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l951_11288e5c97_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l950_7de07bd2bf_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l951_11288e5c97_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l952_472874aa9d_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l952_472874aa9d_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l952_472874aa9d_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l950_7de07bd2bf_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l951_11288e5c97_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l949_8b2ab5495f_5.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l953_200146000a_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l953_200146000a_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd(state, local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2, local_t2p_l1005_b9cccd6e93_3, local_t2p_l1006_14395d4aad_4, local_t2p_l1007_cf393ce8a8_5, local_t2p_l1008_bf0a245b94_6, local_t2p_l1009_59750beb02_7):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd, unit_4d89f1d7a209, unit_7e146a847f0c, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd = True
    with state._heap.frame(state, (local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2, local_t2p_l1005_b9cccd6e93_3, local_t2p_l1006_14395d4aad_4, local_t2p_l1007_cf393ce8a8_5, local_t2p_l1008_bf0a245b94_6, local_t2p_l1009_59750beb02_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1010_9d06159309_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1010_9d06159309_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1010_9d06159309_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "construct"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1011_0b8148a55f_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1011_0b8148a55f_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1010_9d06159309_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1011_0b8148a55f_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1012_d9641f60b9_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1012_d9641f60b9_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1012_d9641f60b9_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1010_9d06159309_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1011_0b8148a55f_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1007_cf393ce8a8_5.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            with _roots.heap.scope_context:
                                try:
                                    value_34 = local_t2p_l1008_bf0a245b94_6.get()
                                    local_t2p_l1013_78f7c393d1_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l1013_78f7c393d1_34)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l1013_78f7c393d1_34
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = "map"
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_37, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l1014_c613cca9a6_41 = value_41
                                    _roots.scopes[-1].append(local_t2p_l1014_c613cca9a6_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l1013_78f7c393d1_34
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1014_c613cca9a6_41
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_44, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l1015_0e45ce844a_47 = value_47
                                    _roots.scopes[-1].append(local_t2p_l1015_0e45ce844a_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = local_t2p_l1015_0e45ce844a_47
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l1013_78f7c393d1_34
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l1014_c613cca9a6_41
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_55 = _Cell("")
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell("")
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(False)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(True)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = local_t2p_l1002_a29de88e82_0.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l1003_db9667e87b_1.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        def value_64(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_65 = capture0.get()
                                                value_66 = _Cell(value_65)
                                                value_67 = capture1.get()
                                                value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                                                value_69 = _Cell(value_68)
                                                return value_64(value_66, value_69)
                                            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc), (state, capture0, capture1,))
                                        value_70 = _roots.keep(value_64(value_61, value_63))
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_55, value_56, value_57, value_58, value_59, value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _roots.keep(_Vector([value_73], 1))
                                        local_t2p_l1016_c31e294762_74 = _roots.bind(_Cell(value_74))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_76 = _roots.keep(local_t2p_l1016_c31e294762_74)
                                    value_77 = value_76
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_50, value_52, value_54, value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = value_79
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l1009_59750beb02_7.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _roots.keep(_Vector([value_33, value_81, value_83], 3))
                            local_t2p_l1017_9476119c8e_84 = _roots.bind(_Cell(value_84))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_86 = _roots.keep(local_t2p_l1017_9476119c8e_84)
                        value_87 = value_86
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = value_89
                _roots.operands[0].append(value_90)
                return value_90
            except (_Return, _Thrown) as _stmt_error:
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
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_91)
                return value_91
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb(state, local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, local_t2p_l1022_a0269abee9_4, local_t2p_l1023_c295018892_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb = True
    with state._heap.frame(state, (local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, local_t2p_l1022_a0269abee9_4, local_t2p_l1023_c295018892_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1018_14cb2ba68c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1019_ac9ed1027f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1023_c295018892_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1020_1030a3f7bd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1021_4bcb4f8976_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1023_c295018892_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1023_c295018892_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1023_c295018892_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31)
                _stmt_stack[-1].append(value_32)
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
