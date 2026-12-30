# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_utils_ts_interp_273233a626 = False
def fn_vendor_loader_src_config_utils_ts_interp_273233a626(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_interp_273233a626"
    global _linked_fn_vendor_loader_src_config_utils_ts_interp_273233a626, unit_232313f05355, unit_4d89f1d7a209, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_interp_273233a626:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_interp_273233a626 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6_67104717c4_5 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    value_7 = local_t2p_l6_67104717c4_5
                    if value_7:
                        _stmt_stack.append([])
                        try:
                            value_8 = _Cell("vendor_loader_src_config_utils_ts:831")
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("isJsExpr")
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(1.0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell("")
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(True)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(True)
                            _stmt_stack[-1].append(value_13)
                            def value_14():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_14()
                                return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f), (state, ))
                            value_15 = _roots.keep(value_14())
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            with _roots.heap.scope_context:
                                try:
                                    value_21 = local_t2p_l5_b0cb50bf84_4.get()
                                    value_22 = _Cell(value_21)
                                    value_23 = _Vector([value_22], 1)
                                    local_t2p_l7_cf2c831fd4_23 = _roots.bind(_Cell(value_23))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_25 = _roots.keep(local_t2p_l7_cf2c831fd4_23)
                                value_26 = value_25
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("isJsExpr")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(True)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_27, value_28, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                            if value_32:
                                try:
                                    local_t2p_l6_67104717c4_5 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = state.global_vendor_loader_src_config_utils_ts_evalua_21dd96e062.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("evaluate")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l4_683efe3e44_3.get()
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = local_t2p_l5_b0cb50bf84_4.get()
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell("__jsExpr")
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _roots.keep(_Vector([value_41, value_46], 2))
                                            local_t2p_l8_73d7c64049_47 = _roots.bind(_Cell(value_47))
                                        value_49 = _roots.keep(local_t2p_l8_73d7c64049_47)
                                        value_50 = value_49
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("evaluate")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(True)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_37, value_39, value_51, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    _roots.operands[0].append(value_54)
                                    return value_54
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_55 = local_t2p_l6_67104717c4_5
                    if value_55:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l5_b0cb50bf84_4.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                                    value_59 = not (value_58)
                                    value_60 = value_59
                                    value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l9_48b1474cb7_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_63 = local_t2p_l9_48b1474cb7_61
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                                if value_65:
                                    value_67 = local_t2p_l9_48b1474cb7_61
                                    value_66 = value_67
                                else:
                                    value_68 = local_t2p_l5_b0cb50bf84_4.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_69)
                                    value_71 = value_70
                                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = "object"
                                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_73, value_76)
                                    value_78 = not (value_77)
                                    value_79 = value_78
                                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                                    _stmt_stack[-1].append(value_80)
                                    value_66 = value_80
                                value_81 = _roots.keep(value_66)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                            if value_83:
                                try:
                                    local_t2p_l6_67104717c4_5 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_84 = local_t2p_l5_b0cb50bf84_4.get()
                                    _roots.operands[0].append(value_84)
                                    return value_84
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
                    value_85 = local_t2p_l6_67104717c4_5
                    if value_85:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_86 = _Cell("Array")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(True)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l10_bfb1783f2d_88 = value_88
                                    _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l10_bfb1783f2d_88
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = "isArray"
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_91, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l11_3de17e38ad_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l10_bfb1783f2d_88
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l11_3de17e38ad_95
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_98, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l12_ce5cecb714_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_103 = local_t2p_l12_ce5cecb714_101
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = local_t2p_l10_bfb1783f2d_88
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l11_3de17e38ad_95
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                with _roots.heap.scope_context:
                                    try:
                                        value_109 = local_t2p_l5_b0cb50bf84_4.get()
                                        value_110 = _Cell(value_109)
                                        value_111 = _Vector([value_110], 1)
                                        local_t2p_l13_7c5e0b83ce_111 = _roots.bind(_Cell(value_111))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_113 = _roots.keep(local_t2p_l13_7c5e0b83ce_111)
                                    value_114 = value_113
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_104, value_106, value_108, value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = value_116
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                            if value_119:
                                try:
                                    local_t2p_l6_67104717c4_5 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_120 = local_t2p_l5_b0cb50bf84_4.get()
                                            local_t2p_l14_1e0578a88a_120 = value_120
                                            _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_120)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_122 = local_t2p_l14_1e0578a88a_120
                                            value_123 = _Cell(value_122)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = "map"
                                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _Cell(value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_123, value_126)
                                            _stmt_stack[-1].append(value_127)
                                            local_t2p_l15_c11a0aeb31_127 = value_127
                                            _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_127)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_129 = local_t2p_l14_1e0578a88a_120
                                            value_130 = _Cell(value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = local_t2p_l15_c11a0aeb31_127
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_130, value_132)
                                            _stmt_stack[-1].append(value_133)
                                            local_t2p_l16_0ee134e0ea_133 = value_133
                                            _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_133)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_135 = local_t2p_l16_0ee134e0ea_133
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = local_t2p_l14_1e0578a88a_120
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = local_t2p_l15_c11a0aeb31_127
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        def value_141():
                                            nonlocal local_t2p_l6_67104717c4_5
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_142 = _Cell("")
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _Cell("")
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = _Cell(False)
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = _Cell(True)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = local_t2p_l4_683efe3e44_3.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    value_148 = _Cell(value_147)
                                                    _stmt_stack[-1].append(value_148)
                                                    def value_149(capture0):
                                                        def invoke(argument1, argument2, argument3, argument4):
                                                            return fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                        def clone():
                                                            value_150 = capture0.get()
                                                            value_151 = _storage._copy_e18b50ad06c684(value_150, True)
                                                            value_152 = _Cell(value_151)
                                                            return value_149(value_152)
                                                        return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa), (state, capture0,))
                                                    value_153 = _roots.keep(value_149(value_148))
                                                    value_154 = _Cell(value_153)
                                                    _stmt_stack[-1].append(value_154)
                                                    value_155 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_142, value_143, value_144, value_145, value_146, value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = _Cell(value_155)
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = _roots.keep(_Vector([value_156], 1))
                                                    local_t2p_l17_abcbcd630c_157 = _roots.bind(_Cell(value_157))
                                                value_159 = _roots.keep(local_t2p_l17_abcbcd630c_157)
                                                value_160 = value_159
                                            return value_160
                                        value_161 = _roots.keep(value_141())
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_136, value_138, value_140, value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = value_163
                                    _roots.operands[0].append(value_164)
                                    return value_164
                            else:
                                pass
                    else:
                        pass
                _stmt_stack.append([])
                try:
                    value_165 = local_t2p_l6_67104717c4_5
                    if value_165:
                        _stmt_stack.append([])
                        try:
                            value_166 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell("valueMap")
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell("valueMap")
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_167, value_168, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_174 = local_t2p_l5_b0cb50bf84_4.get()
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell("")
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("")
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(False)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(True)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = local_t2p_l4_683efe3e44_3.get()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    def value_183(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_184 = capture0.get()
                                            value_185 = _storage._copy_e18b50ad06c684(value_184, True)
                                            value_186 = _Cell(value_185)
                                            return value_183(value_186)
                                        return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b), (state, capture0,))
                                    value_187 = _roots.keep(value_183(value_182))
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_176, value_177, value_178, value_179, value_180, value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _roots.keep(_Vector([value_175, value_190], 2))
                                    local_t2p_l18_8601e4b9fd_191 = _roots.bind(_Cell(value_191))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_193 = _roots.keep(local_t2p_l18_8601e4b9fd_191)
                                value_194 = value_193
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell("valueMap")
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell(True)
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_171, value_173, value_195, value_196, value_197)
                            _stmt_stack[-1].append(value_198)
                            _roots.operands[0].append(value_198)
                            return value_198
                        except (_Return, _Thrown) as _stmt_error:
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
                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_199)
                return value_199
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_isJsEx_275fa759b9 = False
def fn_vendor_loader_src_config_utils_ts_isJsEx_275fa759b9(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_isJsEx_275fa759b9"
    global _linked_fn_vendor_loader_src_config_utils_ts_isJsEx_275fa759b9, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_isJsEx_275fa759b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_isJsEx_275fa759b9 = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l22_ac72df1520_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("Object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_6, value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l23_70c7383ef8_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l23_70c7383ef8_13
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                    if value_17:
                        value_19 = local_t2p_l22_ac72df1520_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("__jsExpr")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_23)
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "string"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_27, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_18 = value_33
                    else:
                        value_34 = local_t2p_l23_70c7383ef8_13
                        value_18 = value_34
                    value_35 = _roots.keep(value_18)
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
            try:
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_format_99e723102c = False
def fn_vendor_loader_src_config_utils_ts_format_99e723102c(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_format_99e723102c"
    global _linked_fn_vendor_loader_src_config_utils_ts_format_99e723102c, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_utils_ts_format_99e723102c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_utils_ts_format_99e723102c = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = ""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l27_bbe1d21ecf_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("filename")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = ":"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_14, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_7, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l27_bbe1d21ecf_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("line")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = ":"
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_28, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l27_bbe1d21ecf_3.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("column")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = ""
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_33, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_21, value_47)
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

_linked_fn_vendor_loader_src_config_utils_ts_format_d0dd41a69c = False
def fn_vendor_loader_src_config_utils_ts_format_d0dd41a69c(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, local_t2p_l33_2273933e52_5):
    "Generated function: fn_vendor_loader_src_config_utils_ts_format_d0dd41a69c"
    global _linked_fn_vendor_loader_src_config_utils_ts_format_d0dd41a69c, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_format_d0dd41a69c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_format_d0dd41a69c = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, local_t2p_l33_2273933e52_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("where")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l34_ff37ecc8ca_9 = value_9
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l34_ff37ecc8ca_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_13 = local_t2p_l33_2273933e52_5.get()
                                        _stmt_stack[-1].append(value_13)
                                        value_14 = _Cell(value_13)
                                        _stmt_stack[-1].append(value_14)
                                        def value_15():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_16 = local_t2p_l32_adacdc6612_4.get()
                                                    local_t2p_l35_b2aa569bbd_16 = value_16
                                                    _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_16)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_18 = local_t2p_l35_b2aa569bbd_16
                                                value_19 = _Cell(value_18)
                                                _stmt_stack[-1].append(value_19)
                                                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                                                if value_20:
                                                    value_22 = _Cell("vendor_loader_src_config_utils_ts:1449")
                                                    _stmt_stack[-1].append(value_22)
                                                    value_23 = _Cell("formatLocation")
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_24)
                                                    value_25 = _Cell("")
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = _Cell(True)
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = _Cell(True)
                                                    _stmt_stack[-1].append(value_27)
                                                    def value_28():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_28()
                                                        return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b), (state, ))
                                                    value_29 = _roots.keep(value_28())
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_22, value_23, value_24, value_25, value_26, value_27, value_30)
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = _Cell(value_31)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = _Cell(value_33)
                                                    _stmt_stack[-1].append(value_34)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_35 = local_t2p_l32_adacdc6612_4.get()
                                                            value_36 = _Cell(value_35)
                                                            value_37 = _Vector([value_36], 1)
                                                            local_t2p_l36_817f2a98e4_37 = _roots.bind(_Cell(value_37))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_39 = _roots.keep(local_t2p_l36_817f2a98e4_37)
                                                        value_40 = value_39
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = _Cell("formatLocation")
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _Cell(True)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_32, value_34, value_41, value_42, value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_21 = value_44
                                                else:
                                                    value_45 = local_t2p_l35_b2aa569bbd_16
                                                    value_21 = value_45
                                                value_46 = _roots.keep(value_21)
                                            return value_46
                                        value_47 = _roots.keep(value_15())
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _roots.keep(_Vector([value_14, value_48], 2))
                                        local_t2p_l37_91a9f6584d_49 = _roots.bind(_Cell(value_49))
                                    value_51 = _roots.keep(local_t2p_l37_91a9f6584d_49)
                                    value_52 = value_51
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_53)
                                _stmt_stack[-1].append(value_54)
                                local_t2p_l38_1ba6fabe56_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_54)
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l38_1ba6fabe56_54
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = "filter"
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l39_f5e4bdac94_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l38_1ba6fabe56_54
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l39_f5e4bdac94_61
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l40_8779ef86a9_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l40_8779ef86a9_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l38_1ba6fabe56_54
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l39_f5e4bdac94_61
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_75 = _Cell("Boolean")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(True)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_75, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _roots.keep(_Vector([value_78], 1))
                                    local_t2p_l41_2e65edf862_79 = _roots.bind(_Cell(value_79))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = _roots.keep(local_t2p_l41_2e65edf862_79)
                                value_82 = value_81
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = value_84
                        local_t2p_l42_cf6373f4d7_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_85)
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l42_cf6373f4d7_85
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = "join"
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l43_afdf41e8b9_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_92)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l42_cf6373f4d7_85
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l43_afdf41e8b9_92
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l44_98e87f3811_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l44_98e87f3811_98
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l42_cf6373f4d7_85
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l43_afdf41e8b9_92
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    with _roots.heap.scope_context:
                        try:
                            value_106 = ", "
                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                            value_108 = _Cell(value_107)
                            value_109 = _Vector([value_108], 1)
                            local_t2p_l45_43479e4ff3_109 = _roots.bind(_Cell(value_109))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_111 = _roots.keep(local_t2p_l45_43479e4ff3_109)
                        value_112 = value_111
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = value_114
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_116)
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l34_ff37ecc8ca_9
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_121)
                if value_122:
                    value_124 = "  - "
                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                    _stmt_stack[-1].append(value_125)
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = local_t2p_l31_c45a39a612_3.get()
                    _stmt_stack[-1].append(value_127)
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_126, value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = " (at "
                    value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                    _stmt_stack[-1].append(value_134)
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = local_t2p_l34_ff37ecc8ca_9
                    value_137 = _Cell(value_136)
                    _stmt_stack[-1].append(value_137)
                    value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = _Cell(value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = ")"
                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                    _stmt_stack[-1].append(value_143)
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_141, value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_135, value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_132, value_148)
                    _stmt_stack[-1].append(value_149)
                    value_123 = value_149
                else:
                    value_150 = "  - "
                    value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                    _stmt_stack[-1].append(value_151)
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = local_t2p_l31_c45a39a612_3.get()
                    _stmt_stack[-1].append(value_153)
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = ""
                    value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                    _stmt_stack[-1].append(value_158)
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_156, value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_152, value_161)
                    _stmt_stack[-1].append(value_162)
                    value_123 = value_162
                _roots.operands[0].append(value_123)
                return value_123
            except (_Return, _Thrown) as _stmt_error:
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
                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_163)
                return value_163
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_format_12bf09c9c1 = False
def fn_vendor_loader_src_config_utils_ts_format_12bf09c9c1(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, local_t2p_l50_a93244f920_4, local_t2p_l51_495981ac44_5):
    "Generated function: fn_vendor_loader_src_config_utils_ts_format_12bf09c9c1"
    global _linked_fn_vendor_loader_src_config_utils_ts_format_12bf09c9c1, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_format_12bf09c9c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_format_12bf09c9c1 = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, local_t2p_l50_a93244f920_4, local_t2p_l51_495981ac44_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("lines")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l52_4223434bf1_9 = value_9
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l52_4223434bf1_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l50_a93244f920_4.get()
                        local_t2p_l53_5fc9cb59f5_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l53_5fc9cb59f5_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "map"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l54_0591951947_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l53_5fc9cb59f5_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l54_0591951947_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l55_88de113ff7_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l55_88de113ff7_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l53_5fc9cb59f5_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l54_0591951947_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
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
                            value_39 = local_t2p_l51_495981ac44_5.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            def value_41(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_42 = capture0.get()
                                    value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                                    value_44 = _Cell(value_43)
                                    return value_41(value_44)
                                return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf), (state, capture0,))
                            value_45 = _roots.keep(value_41(value_40))
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_34, value_35, value_36, value_37, value_38, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l56_3eec12e389_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l56_3eec12e389_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = ""
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l49_dfa465f779_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_60, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = ":\n"
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l52_4223434bf1_9
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l57_b6d032597d_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l57_b6d032597d_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l57_b6d032597d_72
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = "join"
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l58_6c79e4146d_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l57_b6d032597d_72
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l58_6c79e4146d_79
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l59_1390630493_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l59_1390630493_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_87 = local_t2p_l59_1390630493_85
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l57_b6d032597d_72
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l58_6c79e4146d_79
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    with _roots.heap.scope_context:
                        try:
                            value_93 = "\n"
                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                            value_95 = _Cell(value_94)
                            value_96 = _Vector([value_95], 1)
                            local_t2p_l60_9f8a8b22eb_96 = _roots.bind(_Cell(value_96))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_98 = _roots.keep(local_t2p_l60_9f8a8b22eb_96)
                        value_99 = value_98
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = value_101
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = ""
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_105, value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_69, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_66, value_112)
                _stmt_stack[-1].append(value_113)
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

_linked_fn_vendor_loader_src_config_utils_ts_reloca_cac7c8eaf0 = False
def fn_vendor_loader_src_config_utils_ts_reloca_cac7c8eaf0(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4, local_t2p_l66_5e235f308e_5):
    "Generated function: fn_vendor_loader_src_config_utils_ts_reloca_cac7c8eaf0"
    global _linked_fn_vendor_loader_src_config_utils_ts_reloca_cac7c8eaf0, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_utils_ts_reloca_cac7c8eaf0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_utils_ts_reloca_cac7c8eaf0 = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4, local_t2p_l66_5e235f308e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l64_adcd6ff785_3.get()
                        local_t2p_l67_c324e1f797_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "message"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        local_t2p_l68_7c1e8a52bd_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_12 = local_t2p_l65_f9c133897b_4.get()
                            local_t2p_l69_b7c6e616fa_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l67_c324e1f797_7
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l68_7c1e8a52bd_10
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l69_b7c6e616fa_12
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
                        value_22 = local_t2p_l69_b7c6e616fa_12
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
                        value_25 = local_t2p_l64_adcd6ff785_3.get()
                        local_t2p_l70_df915044d4_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_27 = "stack"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        local_t2p_l71_410ee583b3_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_28)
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
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = _Vector([], 0)
                                            local_t2p_l72_8a8b358134_30 = _roots.bind(_Cell(value_30))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_32 = local_t2p_l72_8a8b358134_30.get()
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = ""
                                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = local_t2p_l64_adcd6ff785_3.get()
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = _Cell(value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell("name")
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_35, value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = ": "
                                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = local_t2p_l65_f9c133897b_4.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = ""
                                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_51, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_47, value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_44, value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = value_32.capacity
                                            try:
                                                value_32.cells.append(_Cell(value_59))
                                                value_61 = len(value_32.cells)
                                                value_32.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                                if value_32.capacity != value_60:
                                                    value_32.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        with _roots.heap.statement_context:
                                            value_62 = _roots.keep(local_t2p_l72_8a8b358134_30)
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = local_t2p_l66_5e235f308e_5.get()
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _Cell(value_64)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_63, value_65)
                                        value_67 = _roots.keep(local_t2p_l72_8a8b358134_30)
                                        value_68 = value_67
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l73_0c46b7f83c_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l73_0c46b7f83c_70
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = "join"
                                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    local_t2p_l74_dfd2936577_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l74_dfd2936577_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l73_0c46b7f83c_70
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l74_dfd2936577_77
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    local_t2p_l75_8904cfc5f1_83 = value_83
                                    _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_85 = local_t2p_l75_8904cfc5f1_83
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l73_0c46b7f83c_70
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = local_t2p_l74_dfd2936577_77
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                with _roots.heap.scope_context:
                                    try:
                                        value_91 = "\n"
                                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                                        value_93 = _Cell(value_92)
                                        value_94 = _Vector([value_93], 1)
                                        local_t2p_l76_7abea40ec6_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_96 = _roots.keep(local_t2p_l76_7abea40ec6_94)
                                    value_97 = value_96
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = value_99
                            local_t2p_l77_93acd82ba8_100 = value_100
                            _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_100)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_102 = local_t2p_l70_df915044d4_25
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l71_410ee583b3_28
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l77_93acd82ba8_100
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(True)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_103, value_105, value_107, value_108)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_110 = local_t2p_l77_93acd82ba8_100
                        value_111 = value_110
                    value_112 = _roots.keep(value_111)
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_113)
                return value_113
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_isPlai_36e057ebaa = False
def fn_vendor_loader_src_config_utils_ts_isPlai_36e057ebaa(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_isPlai_36e057ebaa"
    global _linked_fn_vendor_loader_src_config_utils_ts_isPlai_36e057ebaa, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_utils_ts_isPlai_36e057ebaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_utils_ts_isPlai_36e057ebaa = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l81_ac80d6242e_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                        value_8 = not (value_7)
                        value_9 = value_8
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                        value_13 = not (value_12)
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l82_620cd159b2_15 = _roots.bind(_Cell(value_15))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_17 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_17:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l82_620cd159b2_15.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                                    if value_20:
                                        def value_21():
                                            _stmt_stack.append([])
                                            try:
                                                value_22 = local_t2p_l81_ac80d6242e_3.get()
                                                _stmt_stack[-1].append(value_22)
                                                value_23 = _Cell(value_22)
                                                _stmt_stack[-1].append(value_23)
                                                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_23)
                                                value_25 = value_24
                                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell(value_26)
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = "object"
                                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_27, value_30)
                                                value_32 = value_31
                                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                                                _stmt_stack[-1].append(value_33)
                                                local_t2p_l82_620cd159b2_15.value = value_33
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_21()
                                    else:
                                        def value_34():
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
                                        value_34()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_35 = local_t2p_l82_620cd159b2_15.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                                    if value_37:
                                        def value_38():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_39 = _Cell("Array")
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = _Cell(True)
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        local_t2p_l83_8862fa430a_41 = value_41
                                                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_41)
                                                    with _roots.heap.statement_context:
                                                        value_43 = local_t2p_l83_8862fa430a_41
                                                        value_44 = _Cell(value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = "isArray"
                                                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        local_t2p_l84_b80febd6a6_48 = value_48
                                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_48)
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l83_8862fa430a_41
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = local_t2p_l84_b80febd6a6_48
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        local_t2p_l85_d19e62c43f_54 = value_54
                                                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_54)
                                                    value_56 = local_t2p_l85_d19e62c43f_54
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l83_8862fa430a_41
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = local_t2p_l84_b80febd6a6_48
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_62 = local_t2p_l81_ac80d6242e_3.get()
                                                            value_63 = _Cell(value_62)
                                                            value_64 = _Vector([value_63], 1)
                                                            local_t2p_l86_e42fdd540d_64 = _roots.bind(_Cell(value_64))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_66 = _roots.keep(local_t2p_l86_e42fdd540d_64)
                                                        value_67 = value_66
                                                    value_68 = _Cell(value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = value_69
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                                                value_73 = not (value_72)
                                                value_74 = value_73
                                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                                                _stmt_stack[-1].append(value_75)
                                                local_t2p_l82_620cd159b2_15.value = value_75
                                        value_38()
                                    else:
                                        def value_76():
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
                                        value_76()
                                with _roots.heap.statement_context:
                                    value_77 = local_t2p_l82_620cd159b2_15.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_78)
                                    if value_79:
                                        def value_80():
                                            with _roots.heap.statement_context:
                                                value_81 = _Cell("vendor_loader_src_config_utils_ts:831")
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = _Cell("isJsExpr")
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = _Cell("")
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = _Cell(True)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell(True)
                                                _stmt_stack[-1].append(value_86)
                                                def value_87():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_87()
                                                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f), (state, ))
                                                value_88 = _roots.keep(value_87())
                                                value_89 = _Cell(value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_81, value_82, value_83, value_84, value_85, value_86, value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _Cell(value_90)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_94 = local_t2p_l81_ac80d6242e_3.get()
                                                        value_95 = _Cell(value_94)
                                                        value_96 = _Vector([value_95], 1)
                                                        local_t2p_l87_b8501ed3b0_96 = _roots.bind(_Cell(value_96))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_98 = _roots.keep(local_t2p_l87_b8501ed3b0_96)
                                                    value_99 = value_98
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell("isJsExpr")
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(True)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_91, value_93, value_100, value_101, value_102)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_104)
                                                value_106 = not (value_105)
                                                value_107 = value_106
                                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                                                _stmt_stack[-1].append(value_108)
                                                local_t2p_l82_620cd159b2_15.value = value_108
                                        value_80()
                                    else:
                                        def value_109():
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
                                        value_109()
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
                    value_110 = local_t2p_l82_620cd159b2_15.get()
                    _stmt_stack[-1].append(value_110)
                    value_111 = value_110
                _roots.operands[0].append(value_111)
                return value_111
            try:
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_112)
                return value_112
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_valida_cbcba279c4 = False
def fn_vendor_loader_src_config_utils_ts_valida_cbcba279c4(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3, local_t2p_l92_887e886a3b_4, local_t2p_l93_bae8f70828_5):
    "Generated function: fn_vendor_loader_src_config_utils_ts_valida_cbcba279c4"
    global _linked_fn_vendor_loader_src_config_utils_ts_valida_cbcba279c4, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_valida_cbcba279c4:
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_valida_cbcba279c4 = True
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3, local_t2p_l92_887e886a3b_4, local_t2p_l93_bae8f70828_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l93_bae8f70828_5.get()
                        local_t2p_l94_457d2acd90_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l94_457d2acd90_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        value_13 = False
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_12 = value_14
                    else:
                        value_15 = local_t2p_l94_457d2acd90_7
                        value_12 = value_15
                    value_16 = _roots.keep(value_12)
                local_t2p_l95_83189293b8_16 = value_16
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("issues")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l96_15cb31a92e_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("check")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l97_710aa6b62f_24 = value_24
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = _Cell("vendor_loader_src_config_utils_ts:3758")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_32()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_26, value_27, value_28, value_29, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l91_73f9084c56_3.get()
                        value_40 = _Cell(value_39)
                        value_41 = _Vector([value_40], 1)
                        local_t2p_l98_fb80d8a83a_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l98_fb80d8a83a_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_36, value_38, value_45, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                value_51 = not (value_50)
                value_52 = value_51
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                if value_55:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_56)
                                        local_t2p_l99_92f082e013_56 = value_56
                                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_56)
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l99_92f082e013_56
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell("message")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = "entry must be an object"
                                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_59, value_60, value_63)
                                    with _roots.heap.statement_context:
                                        value_65 = local_t2p_l99_92f082e013_56
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell("path")
                                        _stmt_stack[-1].append(value_67)
                                        def value_68():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_69 = _Vector([], 0)
                                                    local_t2p_l100_b145b592de_69 = _roots.bind(_Cell(value_69))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_71 = _roots.keep(local_t2p_l100_b145b592de_69)
                                                value_72 = value_71
                                            return value_72
                                        value_73 = _roots.keep(value_68())
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_66, value_67, value_76)
                                    value_78 = local_t2p_l99_92f082e013_56
                                    value_79 = value_78
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _roots.keep(_Vector([value_80], 1))
                                local_t2p_l101_11840e347f_81 = _roots.bind(_Cell(value_81))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l101_11840e347f_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_85)
                        _stmt_stack[-1].append(value_86)
                        raise _Return(value_86)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l96_15cb31a92e_20.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                with _roots.heap.scope_context:
                    try:
                        value_89 = _Vector([], 0)
                        local_t2p_l102_cfdbf1cea5_89 = _roots.bind(_Cell(value_89))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = _roots.keep(local_t2p_l102_cfdbf1cea5_89)
                    value_92 = value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l97_710aa6b62f_24
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("check")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(3.0)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(False)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(True)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l91_73f9084c56_3.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l96_15cb31a92e_20.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                def value_108(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_109 = capture0.get()
                        value_110 = _storage._copy_e18b50ad06c684(value_109, True)
                        value_111 = _Cell(value_110)
                        value_112 = capture1.get()
                        value_113 = _Cell(value_112)
                        return value_108(value_111, value_113)
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1), (state, capture0, capture1,))
                value_114 = _roots.keep(value_108(value_105, value_107))
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_99, value_100, value_101, value_102, value_103, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l97_710aa6b62f_24
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_125 = "id"
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = "a string"
                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("")
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(1.0)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(False)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(True)
                        _stmt_stack[-1].append(value_135)
                        def value_136():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_136()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e), (state, ))
                        value_137 = _roots.keep(value_136())
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_131, value_132, value_133, value_134, value_135, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _roots.keep(_Vector([value_127, value_130, value_140], 3))
                        local_t2p_l103_c6600a5705_141 = _roots.bind(_Cell(value_141))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_143 = _roots.keep(local_t2p_l103_c6600a5705_141)
                    value_144 = value_143
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("check")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(True)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_122, value_124, value_145, value_146, value_147)
                _stmt_stack[-1].append(value_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_149 = local_t2p_l97_710aa6b62f_24
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_155 = "name"
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = "a string"
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell("")
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(1.0)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell("")
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(False)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(True)
                        _stmt_stack[-1].append(value_165)
                        def value_166():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_166()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f), (state, ))
                        value_167 = _roots.keep(value_166())
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_161, value_162, value_163, value_164, value_165, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = True
                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_171,))
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _roots.keep(_Vector([value_157, value_160, value_170, value_173], 4))
                        local_t2p_l104_7e36effbcb_174 = _roots.bind(_Cell(value_174))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_176 = _roots.keep(local_t2p_l104_7e36effbcb_174)
                    value_177 = value_176
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("check")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(True)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_152, value_154, value_178, value_179, value_180)
                _stmt_stack[-1].append(value_181)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_182 = local_t2p_l97_710aa6b62f_24
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_188 = "group"
                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = "a boolean"
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell("")
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(1.0)
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell("")
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(False)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(True)
                        _stmt_stack[-1].append(value_198)
                        def value_199():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_199()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad), (state, ))
                        value_200 = _roots.keep(value_199())
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_194, value_195, value_196, value_197, value_198, value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _roots.keep(_Vector([value_190, value_193, value_203], 3))
                        local_t2p_l105_94afa48e74_204 = _roots.bind(_Cell(value_204))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_206 = _roots.keep(local_t2p_l105_94afa48e74_204)
                    value_207 = value_206
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("check")
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(True)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_185, value_187, value_208, value_209, value_210)
                _stmt_stack[-1].append(value_211)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l97_710aa6b62f_24
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_218 = "disabled"
                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = "a boolean"
                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell("")
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(1.0)
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell("")
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(False)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(True)
                        _stmt_stack[-1].append(value_228)
                        def value_229():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_229()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6), (state, ))
                        value_230 = _roots.keep(value_229())
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_224, value_225, value_226, value_227, value_228, value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _roots.keep(_Vector([value_220, value_223, value_233], 3))
                        local_t2p_l106_ce297db04e_234 = _roots.bind(_Cell(value_234))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_236 = _roots.keep(local_t2p_l106_ce297db04e_234)
                    value_237 = value_236
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell("check")
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(True)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_215, value_217, value_238, value_239, value_240)
                _stmt_stack[-1].append(value_241)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_242 = local_t2p_l91_73f9084c56_3.get()
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("group")
                _stmt_stack[-1].append(value_244)
                value_245 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_243, value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = True
                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_246, value_249)
                value_251 = value_250
                value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_251,))
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_253)
                if value_254:
                    _stmt_stack.append([])
                    try:
                        value_255 = local_t2p_l97_710aa6b62f_24
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_261 = "config"
                                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                _stmt_stack[-1].append(value_262)
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = "an array"
                                value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                _stmt_stack[-1].append(value_265)
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell("Array")
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell(True)
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_267, value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = _Cell("isArray")
                                _stmt_stack[-1].append(value_271)
                                value_272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_270, value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = True
                                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_274,))
                                _stmt_stack[-1].append(value_275)
                                value_276 = _Cell(value_275)
                                _stmt_stack[-1].append(value_276)
                                value_277 = _roots.keep(_Vector([value_263, value_266, value_273, value_276], 4))
                                local_t2p_l107_4e12ac27c8_277 = _roots.bind(_Cell(value_277))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_279 = _roots.keep(local_t2p_l107_4e12ac27c8_277)
                            value_280 = value_279
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell("check")
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell(True)
                        _stmt_stack[-1].append(value_283)
                        value_284 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_258, value_260, value_281, value_282, value_283)
                        _stmt_stack[-1].append(value_284)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_285 = local_t2p_l97_710aa6b62f_24
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_291 = "inject"
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = "an array or an object"
                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("")
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(1.0)
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell("")
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(False)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(True)
                        _stmt_stack[-1].append(value_301)
                        def value_302():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_302()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60), (state, ))
                        value_303 = _roots.keep(value_302())
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_297, value_298, value_299, value_300, value_301, value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _roots.keep(_Vector([value_293, value_296, value_306], 3))
                        local_t2p_l108_d9cd7b3475_307 = _roots.bind(_Cell(value_307))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_309 = _roots.keep(local_t2p_l108_d9cd7b3475_307)
                    value_310 = value_309
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell("check")
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(True)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_288, value_290, value_311, value_312, value_313)
                _stmt_stack[-1].append(value_314)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_315 = _Cell("Array")
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(True)
                        _stmt_stack[-1].append(value_316)
                        value_317 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_315, value_316)
                        _stmt_stack[-1].append(value_317)
                        local_t2p_l109_9cb708f1bd_317 = value_317
                        _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_317)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l109_9cb708f1bd_317
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = "isArray"
                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_320, value_323)
                        _stmt_stack[-1].append(value_324)
                        local_t2p_l110_ea352cdc7a_324 = value_324
                        _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_324)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_326 = local_t2p_l109_9cb708f1bd_317
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = local_t2p_l110_ea352cdc7a_324
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_327, value_329)
                        _stmt_stack[-1].append(value_330)
                        local_t2p_l111_90fcc95819_330 = value_330
                        _roots.scopes[-1].append(local_t2p_l111_90fcc95819_330)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_332 = local_t2p_l111_90fcc95819_330
                    value_333 = _Cell(value_332)
                    _stmt_stack[-1].append(value_333)
                    value_334 = local_t2p_l109_9cb708f1bd_317
                    value_335 = _Cell(value_334)
                    _stmt_stack[-1].append(value_335)
                    value_336 = local_t2p_l110_ea352cdc7a_324
                    value_337 = _Cell(value_336)
                    _stmt_stack[-1].append(value_337)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_338 = local_t2p_l91_73f9084c56_3.get()
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = _Cell("inject")
                            _stmt_stack[-1].append(value_340)
                            value_341 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_339, value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = _roots.keep(_Vector([value_342], 1))
                            local_t2p_l112_d2555c70f0_343 = _roots.bind(_Cell(value_343))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_345 = _roots.keep(local_t2p_l112_d2555c70f0_343)
                        value_346 = value_345
                    value_347 = _Cell(value_346)
                    _stmt_stack[-1].append(value_347)
                    value_348 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_333, value_335, value_337, value_347)
                    _stmt_stack[-1].append(value_348)
                    value_349 = value_348
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_350)
                if value_351:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_352 = local_t2p_l91_73f9084c56_3.get()
                                _stmt_stack[-1].append(value_352)
                                value_353 = _Cell(value_352)
                                _stmt_stack[-1].append(value_353)
                                value_354 = _Cell("inject")
                                _stmt_stack[-1].append(value_354)
                                value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_353, value_354)
                                _stmt_stack[-1].append(value_355)
                                local_t2p_l113_2af19f2002_355 = value_355
                                _roots.scopes[-1].append(local_t2p_l113_2af19f2002_355)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_357 = local_t2p_l113_2af19f2002_355
                                value_358 = _Cell(value_357)
                                _stmt_stack[-1].append(value_358)
                                value_359 = "forEach"
                                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                                _stmt_stack[-1].append(value_360)
                                value_361 = _Cell(value_360)
                                _stmt_stack[-1].append(value_361)
                                value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_358, value_361)
                                _stmt_stack[-1].append(value_362)
                                local_t2p_l114_c1b047f1d0_362 = value_362
                                _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_362)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_364 = local_t2p_l113_2af19f2002_355
                                value_365 = _Cell(value_364)
                                _stmt_stack[-1].append(value_365)
                                value_366 = local_t2p_l114_c1b047f1d0_362
                                value_367 = _Cell(value_366)
                                _stmt_stack[-1].append(value_367)
                                value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_365, value_367)
                                _stmt_stack[-1].append(value_368)
                                local_t2p_l115_7d3eede67d_368 = value_368
                                _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_368)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_370 = local_t2p_l115_7d3eede67d_368
                            value_371 = _Cell(value_370)
                            _stmt_stack[-1].append(value_371)
                            value_372 = local_t2p_l113_2af19f2002_355
                            value_373 = _Cell(value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = local_t2p_l114_c1b047f1d0_362
                            value_375 = _Cell(value_374)
                            _stmt_stack[-1].append(value_375)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_376 = _Cell("")
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = _Cell("")
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = _Cell(False)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = _Cell(True)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = local_t2p_l96_15cb31a92e_20.get()
                                    _stmt_stack[-1].append(value_381)
                                    value_382 = _Cell(value_381)
                                    _stmt_stack[-1].append(value_382)
                                    def value_383(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_384 = capture0.get()
                                            value_385 = _Cell(value_384)
                                            return value_383(value_385)
                                        return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f), (state, capture0,))
                                    value_386 = _roots.keep(value_383(value_382))
                                    value_387 = _Cell(value_386)
                                    _stmt_stack[-1].append(value_387)
                                    value_388 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_376, value_377, value_378, value_379, value_380, value_387)
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = _Cell(value_388)
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = _roots.keep(_Vector([value_389], 1))
                                    local_t2p_l116_1b5eaeac14_390 = _roots.bind(_Cell(value_390))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_392 = _roots.keep(local_t2p_l116_1b5eaeac14_390)
                                value_393 = value_392
                            value_394 = _Cell(value_393)
                            _stmt_stack[-1].append(value_394)
                            value_395 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_371, value_373, value_375, value_394)
                            _stmt_stack[-1].append(value_395)
                            value_396 = value_395
                    except (_Return, _Thrown) as _stmt_error:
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
                value_397 = local_t2p_l97_710aa6b62f_24
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell(value_401)
                _stmt_stack[-1].append(value_402)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_403 = "intercept"
                        value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_403,))
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = "an object"
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = _Cell("vendor_loader_src_config_utils_ts:3758")
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell("isPlainObject")
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell(1.0)
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell("")
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(True)
                        _stmt_stack[-1].append(value_413)
                        value_414 = _Cell(True)
                        _stmt_stack[-1].append(value_414)
                        def value_415():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_415()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6), (state, ))
                        value_416 = _roots.keep(value_415())
                        value_417 = _Cell(value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_409, value_410, value_411, value_412, value_413, value_414, value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = _roots.keep(_Vector([value_405, value_408, value_419], 3))
                        local_t2p_l117_eddef7ff3e_420 = _roots.bind(_Cell(value_420))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_422 = _roots.keep(local_t2p_l117_eddef7ff3e_420)
                    value_423 = value_422
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = _Cell("check")
                _stmt_stack[-1].append(value_425)
                value_426 = _Cell(True)
                _stmt_stack[-1].append(value_426)
                value_427 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_400, value_402, value_424, value_425, value_426)
                _stmt_stack[-1].append(value_427)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_428 = local_t2p_l97_710aa6b62f_24
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                value_430 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell(value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_434 = "isolate"
                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = "an object"
                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell("vendor_loader_src_config_utils_ts:3758")
                        _stmt_stack[-1].append(value_440)
                        value_441 = _Cell("isPlainObject")
                        _stmt_stack[-1].append(value_441)
                        value_442 = _Cell(1.0)
                        _stmt_stack[-1].append(value_442)
                        value_443 = _Cell("")
                        _stmt_stack[-1].append(value_443)
                        value_444 = _Cell(True)
                        _stmt_stack[-1].append(value_444)
                        value_445 = _Cell(True)
                        _stmt_stack[-1].append(value_445)
                        def value_446():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_446()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6), (state, ))
                        value_447 = _roots.keep(value_446())
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_440, value_441, value_442, value_443, value_444, value_445, value_448)
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = _roots.keep(_Vector([value_436, value_439, value_450], 3))
                        local_t2p_l118_0f6ac37989_451 = _roots.bind(_Cell(value_451))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_453 = _roots.keep(local_t2p_l118_0f6ac37989_451)
                    value_454 = value_453
                value_455 = _Cell(value_454)
                _stmt_stack[-1].append(value_455)
                value_456 = _Cell("check")
                _stmt_stack[-1].append(value_456)
                value_457 = _Cell(True)
                _stmt_stack[-1].append(value_457)
                value_458 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_431, value_433, value_455, value_456, value_457)
                _stmt_stack[-1].append(value_458)
            except (_Return, _Thrown) as _stmt_error:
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
                value_459 = _Cell("vendor_loader_src_config_utils_ts:3758")
                _stmt_stack[-1].append(value_459)
                value_460 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_460)
                value_461 = _Cell(1.0)
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell("")
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell(True)
                _stmt_stack[-1].append(value_463)
                value_464 = _Cell(True)
                _stmt_stack[-1].append(value_464)
                def value_465():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_465()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6), (state, ))
                value_466 = _roots.keep(value_465())
                value_467 = _Cell(value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_459, value_460, value_461, value_462, value_463, value_464, value_467)
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(value_470)
                _stmt_stack[-1].append(value_471)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_472 = local_t2p_l91_73f9084c56_3.get()
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell(value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell("isolate")
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_473, value_474)
                        _stmt_stack[-1].append(value_475)
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = _roots.keep(_Vector([value_476], 1))
                        local_t2p_l119_ee62bc8e3f_477 = _roots.bind(_Cell(value_477))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_479 = _roots.keep(local_t2p_l119_ee62bc8e3f_477)
                    value_480 = value_479
                value_481 = _Cell(value_480)
                _stmt_stack[-1].append(value_481)
                value_482 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_482)
                value_483 = _Cell(True)
                _stmt_stack[-1].append(value_483)
                value_484 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_469, value_471, value_481, value_482, value_483)
                _stmt_stack[-1].append(value_484)
                value_485 = _Cell(value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_485)
                if value_486:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_487 = _Cell("Object")
                                        _stmt_stack[-1].append(value_487)
                                        value_488 = _Cell(True)
                                        _stmt_stack[-1].append(value_488)
                                        value_489 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_487, value_488)
                                        _stmt_stack[-1].append(value_489)
                                        local_t2p_l120_83e9545801_489 = value_489
                                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_489)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_491 = local_t2p_l120_83e9545801_489
                                        value_492 = _Cell(value_491)
                                        _stmt_stack[-1].append(value_492)
                                        value_493 = "entries"
                                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                                        _stmt_stack[-1].append(value_494)
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_492, value_495)
                                        _stmt_stack[-1].append(value_496)
                                        local_t2p_l121_e79894b9e9_496 = value_496
                                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_496)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_498 = local_t2p_l120_83e9545801_489
                                        value_499 = _Cell(value_498)
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = local_t2p_l121_e79894b9e9_496
                                        value_501 = _Cell(value_500)
                                        _stmt_stack[-1].append(value_501)
                                        value_502 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_499, value_501)
                                        _stmt_stack[-1].append(value_502)
                                        local_t2p_l122_6062ad4e09_502 = value_502
                                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_502)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_504 = local_t2p_l122_6062ad4e09_502
                                    value_505 = _Cell(value_504)
                                    _stmt_stack[-1].append(value_505)
                                    value_506 = local_t2p_l120_83e9545801_489
                                    value_507 = _Cell(value_506)
                                    _stmt_stack[-1].append(value_507)
                                    value_508 = local_t2p_l121_e79894b9e9_496
                                    value_509 = _Cell(value_508)
                                    _stmt_stack[-1].append(value_509)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_510 = local_t2p_l91_73f9084c56_3.get()
                                            _stmt_stack[-1].append(value_510)
                                            value_511 = _Cell(value_510)
                                            _stmt_stack[-1].append(value_511)
                                            value_512 = _Cell("isolate")
                                            _stmt_stack[-1].append(value_512)
                                            value_513 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_511, value_512)
                                            _stmt_stack[-1].append(value_513)
                                            value_514 = _Cell(value_513)
                                            _stmt_stack[-1].append(value_514)
                                            value_515 = _roots.keep(_Vector([value_514], 1))
                                            local_t2p_l123_b768544202_515 = _roots.bind(_Cell(value_515))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_517 = _roots.keep(local_t2p_l123_b768544202_515)
                                        value_518 = value_517
                                    value_519 = _Cell(value_518)
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_505, value_507, value_509, value_519)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = value_520
                                value_522 = _Cell(value_521)
                                _stmt_stack[-1].append(value_522)
                                value_523 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_522)
                                _stmt_stack[-1].append(value_523)
                                local_t2p_l124_90f030d837_523 = _roots.bind(_Cell(value_523))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_525 = local_t2p_l124_90f030d837_523.get()
                                _stmt_stack[-1].append(value_525)
                                value_526 = _Cell(value_525)
                                _stmt_stack[-1].append(value_526)
                                value_527 = _Cell(0.0)
                                _stmt_stack[-1].append(value_527)
                                value_528 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_526, value_527)
                                local_t2p_l125_dfc203f750_528 = value_528
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_530 = None
                                try:
                                    try:
                                        def value_532():
                                            nonlocal local_t2p_l125_dfc203f750_528
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_533 = local_t2p_l125_dfc203f750_528
                                                        value_534 = value_533 >= 0.0
                                                        value_535 = value_534
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_535:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_536 = local_t2p_l124_90f030d837_523.get()
                                                                _stmt_stack[-1].append(value_536)
                                                                value_537 = _Cell(value_536)
                                                                _stmt_stack[-1].append(value_537)
                                                                value_538 = local_t2p_l125_dfc203f750_528
                                                                value_539 = _Cell(value_538)
                                                                _stmt_stack[-1].append(value_539)
                                                                value_540 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_537, value_539)
                                                                _stmt_stack[-1].append(value_540)
                                                                value_541 = _Cell(value_540)
                                                                _stmt_stack[-1].append(value_541)
                                                                value_542 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_541)
                                                                _stmt_stack[-1].append(value_542)
                                                                local_t2p_l126_a538c967b7_542 = _roots.bind(_Cell(value_542))
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        local_t2p_l127_ca7e0756c7_543 = _roots.bind(_Cell(None, False))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_545 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_547 = local_t2p_l126_a538c967b7_542.get()
                                                                                    _stmt_stack[-1].append(value_547)
                                                                                    value_548 = _Cell(value_547)
                                                                                    _stmt_stack[-1].append(value_548)
                                                                                    value_549 = _Cell(0.0)
                                                                                    _stmt_stack[-1].append(value_549)
                                                                                    value_550 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_548, value_549)
                                                                                    _stmt_stack[-1].append(value_550)
                                                                                    value_551 = _Cell(value_550)
                                                                                    _stmt_stack[-1].append(value_551)
                                                                                    value_552 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_551)
                                                                                    local_t2p_l127_ca7e0756c7_543.value = value_552
                                                                            except _Thrown as value_546:
                                                                                if value_546.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l128_3a025aedb1_552 = _roots.bind(_Cell(value_546.value))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_554 = None
                                                                                            try:
                                                                                                try:
                                                                                                    def value_556():
                                                                                                        nonlocal local_t2p_l125_dfc203f750_528
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_557 = None
                                                                                                            try:
                                                                                                                try:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_559 = local_t2p_l126_a538c967b7_542.get()
                                                                                                                        _stmt_stack[-1].append(value_559)
                                                                                                                        value_560 = _Cell(value_559)
                                                                                                                        _stmt_stack[-1].append(value_560)
                                                                                                                        value_561 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_560)
                                                                                                                except _Thrown as value_558:
                                                                                                                    if value_558.type_key == "_exception_e18b50ad06c684":
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            local_t2p_l129_56603719a4_561 = _roots.bind(_Cell(value_558.value))
                                                                                                                    else:
                                                                                                                        raise
                                                                                                            except BaseException as value_558:
                                                                                                                value_557 = value_558
                                                                                                            if not isinstance(value_557, (_Exit, _Abort)):
                                                                                                                try:
                                                                                                                    with _Unwinding(state, value_557):
                                                                                                                        pass
                                                                                                                except BaseException as value_558:
                                                                                                                    value_557 = value_558
                                                                                                            if value_557 is not None:
                                                                                                                raise value_557
                                                                                                    value_556()
                                                                                                except _Thrown as value_555:
                                                                                                    if value_555.type_key == "_exception_e18b50ad06c684":
                                                                                                        with _roots.heap.scope_context:
                                                                                                            local_t2p_l130_57da4bd172_562 = _roots.bind(_Cell(value_555.value))
                                                                                                    else:
                                                                                                        raise
                                                                                            except BaseException as value_555:
                                                                                                value_554 = value_555
                                                                                            if not isinstance(value_554, (_Exit, _Abort)):
                                                                                                try:
                                                                                                    with _Unwinding(state, value_554):
                                                                                                        pass
                                                                                                except BaseException as value_555:
                                                                                                    value_554 = value_555
                                                                                            if value_554 is not None:
                                                                                                raise value_554
                                                                                        with _roots.heap.statement_context:
                                                                                            value_564 = local_t2p_l128_3a025aedb1_552.get()
                                                                                            _stmt_stack[-1].append(value_564)
                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_564, True)
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_546:
                                                                            value_545 = value_546
                                                                        if not isinstance(value_545, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_545):
                                                                                    pass
                                                                            except BaseException as value_546:
                                                                                value_545 = value_546
                                                                        if value_545 is not None:
                                                                            raise value_545
                                                                    value_565 = local_t2p_l127_ca7e0756c7_543.get()
                                                                    value_566 = _roots.keep(value_565)
                                                                local_t2p_l131_8161343142_566 = value_566
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        local_t2p_l132_5f21fb8a24_567 = _roots.bind(_Cell(None, False))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_569 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_571 = local_t2p_l126_a538c967b7_542.get()
                                                                                    _stmt_stack[-1].append(value_571)
                                                                                    value_572 = _Cell(value_571)
                                                                                    _stmt_stack[-1].append(value_572)
                                                                                    value_573 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_573)
                                                                                    value_574 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_572, value_573)
                                                                                    _stmt_stack[-1].append(value_574)
                                                                                    local_t2p_l132_5f21fb8a24_567.value = value_574
                                                                            except _Thrown as value_570:
                                                                                if value_570.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l133_93c8fd8dd5_574 = _roots.bind(_Cell(value_570.value))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_576 = None
                                                                                            try:
                                                                                                try:
                                                                                                    def value_578():
                                                                                                        nonlocal local_t2p_l125_dfc203f750_528, local_t2p_l131_8161343142_566
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_579 = None
                                                                                                            try:
                                                                                                                try:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_581 = local_t2p_l126_a538c967b7_542.get()
                                                                                                                        _stmt_stack[-1].append(value_581)
                                                                                                                        value_582 = _Cell(value_581)
                                                                                                                        _stmt_stack[-1].append(value_582)
                                                                                                                        value_583 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_582)
                                                                                                                except _Thrown as value_580:
                                                                                                                    if value_580.type_key == "_exception_e18b50ad06c684":
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            local_t2p_l134_a802cd0be7_583 = _roots.bind(_Cell(value_580.value))
                                                                                                                    else:
                                                                                                                        raise
                                                                                                            except BaseException as value_580:
                                                                                                                value_579 = value_580
                                                                                                            if not isinstance(value_579, (_Exit, _Abort)):
                                                                                                                try:
                                                                                                                    with _Unwinding(state, value_579):
                                                                                                                        pass
                                                                                                                except BaseException as value_580:
                                                                                                                    value_579 = value_580
                                                                                                            if value_579 is not None:
                                                                                                                raise value_579
                                                                                                    value_578()
                                                                                                except _Thrown as value_577:
                                                                                                    if value_577.type_key == "_exception_e18b50ad06c684":
                                                                                                        with _roots.heap.scope_context:
                                                                                                            local_t2p_l135_096085a258_584 = _roots.bind(_Cell(value_577.value))
                                                                                                    else:
                                                                                                        raise
                                                                                            except BaseException as value_577:
                                                                                                value_576 = value_577
                                                                                            if not isinstance(value_576, (_Exit, _Abort)):
                                                                                                try:
                                                                                                    with _Unwinding(state, value_576):
                                                                                                        pass
                                                                                                except BaseException as value_577:
                                                                                                    value_576 = value_577
                                                                                            if value_576 is not None:
                                                                                                raise value_576
                                                                                        with _roots.heap.statement_context:
                                                                                            value_586 = local_t2p_l133_93c8fd8dd5_574.get()
                                                                                            _stmt_stack[-1].append(value_586)
                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_586, True)
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_570:
                                                                            value_569 = value_570
                                                                        if not isinstance(value_569, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_569):
                                                                                    pass
                                                                            except BaseException as value_570:
                                                                                value_569 = value_570
                                                                        if value_569 is not None:
                                                                            raise value_569
                                                                    value_587 = local_t2p_l132_5f21fb8a24_567.get()
                                                                    _stmt_stack[-1].append(value_587)
                                                                    value_588 = value_587
                                                                local_t2p_l136_ae846fa7aa_588 = value_588
                                                                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_588)
                                                            with _roots.heap.statement_context:
                                                                value_590 = local_t2p_l126_a538c967b7_542.get()
                                                                _stmt_stack[-1].append(value_590)
                                                                value_591 = _Cell(value_590)
                                                                _stmt_stack[-1].append(value_591)
                                                                value_592 = _Cell(2.0)
                                                                _stmt_stack[-1].append(value_592)
                                                                value_593 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_591, value_592)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_594 = local_t2p_l136_ae846fa7aa_588
                                                                        value_595 = _Cell(value_594)
                                                                        _stmt_stack[-1].append(value_595)
                                                                        value_596 = True
                                                                        value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_596,))
                                                                        _stmt_stack[-1].append(value_597)
                                                                        value_598 = _Cell(value_597)
                                                                        _stmt_stack[-1].append(value_598)
                                                                        value_599 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_595, value_598)
                                                                        value_600 = value_599
                                                                        value_601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_600,))
                                                                        _stmt_stack[-1].append(value_601)
                                                                        local_t2p_l137_81d478ef98_601 = value_601
                                                                        _roots.scopes[-1].append(local_t2p_l137_81d478ef98_601)
                                                                    value_603 = local_t2p_l137_81d478ef98_601
                                                                    value_604 = _Cell(value_603)
                                                                    _stmt_stack[-1].append(value_604)
                                                                    value_605 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_604)
                                                                    if value_605:
                                                                        value_607 = local_t2p_l137_81d478ef98_601
                                                                        value_606 = value_607
                                                                    else:
                                                                        value_608 = local_t2p_l136_ae846fa7aa_588
                                                                        value_609 = _Cell(value_608)
                                                                        _stmt_stack[-1].append(value_609)
                                                                        value_610 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_609)
                                                                        value_611 = value_610
                                                                        value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_611,))
                                                                        _stmt_stack[-1].append(value_612)
                                                                        value_613 = _Cell(value_612)
                                                                        _stmt_stack[-1].append(value_613)
                                                                        value_614 = "string"
                                                                        value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_614,))
                                                                        _stmt_stack[-1].append(value_615)
                                                                        value_616 = _Cell(value_615)
                                                                        _stmt_stack[-1].append(value_616)
                                                                        value_617 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_613, value_616)
                                                                        value_618 = value_617
                                                                        value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_618,))
                                                                        _stmt_stack[-1].append(value_619)
                                                                        value_606 = value_619
                                                                    value_620 = _roots.keep(value_606)
                                                                value_621 = _Cell(value_620)
                                                                _stmt_stack[-1].append(value_621)
                                                                value_622 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_621)
                                                                if value_622:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_623 = local_t2p_l96_15cb31a92e_20.get()
                                                                        _stmt_stack[-1].append(value_623)
                                                                        value_624 = _Cell(value_623)
                                                                        _stmt_stack[-1].append(value_624)
                                                                        value_625 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_624)
                                                                        _stmt_stack[-1].append(value_625)
                                                                        local_t2p_l138_ca7e7b6362_625 = value_625
                                                                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_625)
                                                                    with _roots.heap.statement_context:
                                                                        value_627 = local_t2p_l138_ca7e7b6362_625
                                                                        value_628 = _Cell(value_627)
                                                                        _stmt_stack[-1].append(value_628)
                                                                        value_629 = "push"
                                                                        value_630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_629,))
                                                                        _stmt_stack[-1].append(value_630)
                                                                        value_631 = _Cell(value_630)
                                                                        _stmt_stack[-1].append(value_631)
                                                                        value_632 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_628, value_631)
                                                                        _stmt_stack[-1].append(value_632)
                                                                        local_t2p_l139_5521bc3a57_632 = value_632
                                                                        _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_632)
                                                                    with _roots.heap.statement_context:
                                                                        value_634 = local_t2p_l138_ca7e7b6362_625
                                                                        value_635 = _Cell(value_634)
                                                                        _stmt_stack[-1].append(value_635)
                                                                        value_636 = local_t2p_l139_5521bc3a57_632
                                                                        value_637 = _Cell(value_636)
                                                                        _stmt_stack[-1].append(value_637)
                                                                        value_638 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_635, value_637)
                                                                        _stmt_stack[-1].append(value_638)
                                                                        local_t2p_l140_e536a2cffc_638 = value_638
                                                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_638)
                                                                    value_640 = local_t2p_l140_e536a2cffc_638
                                                                    value_641 = _Cell(value_640)
                                                                    _stmt_stack[-1].append(value_641)
                                                                    value_642 = local_t2p_l138_ca7e7b6362_625
                                                                    value_643 = _Cell(value_642)
                                                                    _stmt_stack[-1].append(value_643)
                                                                    value_644 = local_t2p_l139_5521bc3a57_632
                                                                    value_645 = _Cell(value_644)
                                                                    _stmt_stack[-1].append(value_645)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_646 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                    _stmt_stack[-1].append(value_646)
                                                                                    local_t2p_l141_870182163f_646 = value_646
                                                                                    _roots.scopes[-1].append(local_t2p_l141_870182163f_646)
                                                                                with _roots.heap.statement_context:
                                                                                    value_648 = local_t2p_l141_870182163f_646
                                                                                    value_649 = _Cell(value_648)
                                                                                    _stmt_stack[-1].append(value_649)
                                                                                    value_650 = _Cell("message")
                                                                                    _stmt_stack[-1].append(value_650)
                                                                                    value_651 = "isolate."
                                                                                    value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_651,))
                                                                                    _stmt_stack[-1].append(value_652)
                                                                                    value_653 = _Cell(value_652)
                                                                                    _stmt_stack[-1].append(value_653)
                                                                                    value_654 = local_t2p_l131_8161343142_566
                                                                                    value_655 = value_654
                                                                                    value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_655,))
                                                                                    _stmt_stack[-1].append(value_656)
                                                                                    value_657 = _Cell(value_656)
                                                                                    _stmt_stack[-1].append(value_657)
                                                                                    value_658 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_657)
                                                                                    _stmt_stack[-1].append(value_658)
                                                                                    value_659 = _Cell(value_658)
                                                                                    _stmt_stack[-1].append(value_659)
                                                                                    value_660 = " must be true or a string"
                                                                                    value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_660,))
                                                                                    _stmt_stack[-1].append(value_661)
                                                                                    value_662 = _Cell(value_661)
                                                                                    _stmt_stack[-1].append(value_662)
                                                                                    value_663 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_659, value_662)
                                                                                    _stmt_stack[-1].append(value_663)
                                                                                    value_664 = _Cell(value_663)
                                                                                    _stmt_stack[-1].append(value_664)
                                                                                    value_665 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_653, value_664)
                                                                                    _stmt_stack[-1].append(value_665)
                                                                                    value_666 = _Cell(value_665)
                                                                                    _stmt_stack[-1].append(value_666)
                                                                                    value_667 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_649, value_650, value_666)
                                                                                with _roots.heap.statement_context:
                                                                                    value_668 = local_t2p_l141_870182163f_646
                                                                                    value_669 = _Cell(value_668)
                                                                                    _stmt_stack[-1].append(value_669)
                                                                                    value_670 = _Cell("path")
                                                                                    _stmt_stack[-1].append(value_670)
                                                                                    def value_671():
                                                                                        nonlocal local_t2p_l125_dfc203f750_528, local_t2p_l131_8161343142_566
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_672 = "isolate"
                                                                                                value_673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_672,))
                                                                                                value_674 = _Cell(value_673)
                                                                                                value_675 = local_t2p_l131_8161343142_566
                                                                                                value_676 = value_675
                                                                                                value_677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_676,))
                                                                                                value_678 = _Cell(value_677)
                                                                                                value_679 = _Vector([value_674, value_678], 2)
                                                                                                local_t2p_l142_7614050236_679 = _roots.bind(_Cell(value_679))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_681 = _roots.keep(local_t2p_l142_7614050236_679)
                                                                                            value_682 = value_681
                                                                                        return value_682
                                                                                    value_683 = _roots.keep(value_671())
                                                                                    value_684 = _Cell(value_683)
                                                                                    _stmt_stack[-1].append(value_684)
                                                                                    value_685 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_684)
                                                                                    _stmt_stack[-1].append(value_685)
                                                                                    value_686 = _Cell(value_685)
                                                                                    _stmt_stack[-1].append(value_686)
                                                                                    value_687 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_669, value_670, value_686)
                                                                                value_688 = local_t2p_l141_870182163f_646
                                                                                value_689 = value_688
                                                                            value_690 = _Cell(value_689)
                                                                            _stmt_stack[-1].append(value_690)
                                                                            value_691 = _roots.keep(_Vector([value_690], 1))
                                                                            local_t2p_l143_6d81c35155_691 = _roots.bind(_Cell(value_691))
                                                                        value_693 = _roots.keep(local_t2p_l143_6d81c35155_691)
                                                                        value_694 = value_693
                                                                    value_695 = _Cell(value_694)
                                                                    _stmt_stack[-1].append(value_695)
                                                                    value_696 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_641, value_643, value_645, value_695)
                                                                    _stmt_stack[-1].append(value_696)
                                                                    value_697 = value_696
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_698 = local_t2p_l124_90f030d837_523.get()
                                                            _stmt_stack[-1].append(value_698)
                                                            value_699 = _Cell(value_698)
                                                            _stmt_stack[-1].append(value_699)
                                                            value_700 = local_t2p_l125_dfc203f750_528
                                                            value_701 = value_700 + 1.0
                                                            value_702 = _Cell(value_701)
                                                            _stmt_stack[-1].append(value_702)
                                                            value_703 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_699, value_702)
                                                            local_t2p_l125_dfc203f750_528 = value_703
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_532()
                                    except _Thrown as value_531:
                                        if value_531.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l144_afba9a0f90_703 = _roots.bind(_Cell(value_531.value))
                                                with _roots.heap.statement_context:
                                                    value_705 = None
                                                    try:
                                                        try:
                                                            def value_707():
                                                                nonlocal local_t2p_l125_dfc203f750_528
                                                                with _roots.heap.statement_context:
                                                                    value_708 = local_t2p_l124_90f030d837_523.get()
                                                                    _stmt_stack[-1].append(value_708)
                                                                    value_709 = _Cell(value_708)
                                                                    _stmt_stack[-1].append(value_709)
                                                                    value_710 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_709)
                                                            value_707()
                                                        except _Thrown as value_706:
                                                            if value_706.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l145_0cd52f4c23_710 = _roots.bind(_Cell(value_706.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_706:
                                                        value_705 = value_706
                                                    if not isinstance(value_705, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_705):
                                                                pass
                                                        except BaseException as value_706:
                                                            value_705 = value_706
                                                    if value_705 is not None:
                                                        raise value_705
                                                _stmt_stack.append([])
                                                try:
                                                    value_712 = local_t2p_l144_afba9a0f90_703.get()
                                                    _stmt_stack[-1].append(value_712)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_712, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_531:
                                    value_530 = value_531
                                if not isinstance(value_530, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_530):
                                            def value_713():
                                                nonlocal local_t2p_l125_dfc203f750_528
                                                _stmt_stack.append([])
                                                try:
                                                    value_714 = local_t2p_l124_90f030d837_523.get()
                                                    _stmt_stack[-1].append(value_714)
                                                    value_715 = _Cell(value_714)
                                                    _stmt_stack[-1].append(value_715)
                                                    value_716 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_715)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_713()
                                    except BaseException as value_531:
                                        value_530 = value_531
                                if value_530 is not None:
                                    raise value_530
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_717 = local_t2p_l95_83189293b8_16
                        local_t2p_l146_e0c98ecf34_717 = _roots.bind(_Cell(value_717))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_719 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_719:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_720 = local_t2p_l146_e0c98ecf34_717.get()
                                    _stmt_stack[-1].append(value_720)
                                    value_721 = _Cell(value_720)
                                    _stmt_stack[-1].append(value_721)
                                    value_722 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_721)
                                    if value_722:
                                        def value_723():
                                            _stmt_stack.append([])
                                            try:
                                                value_724 = local_t2p_l91_73f9084c56_3.get()
                                                _stmt_stack[-1].append(value_724)
                                                value_725 = _Cell(value_724)
                                                _stmt_stack[-1].append(value_725)
                                                value_726 = _Cell("group")
                                                _stmt_stack[-1].append(value_726)
                                                value_727 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_725, value_726)
                                                _stmt_stack[-1].append(value_727)
                                                value_728 = _Cell(value_727)
                                                _stmt_stack[-1].append(value_728)
                                                value_729 = True
                                                value_730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_729,))
                                                _stmt_stack[-1].append(value_730)
                                                value_731 = _Cell(value_730)
                                                _stmt_stack[-1].append(value_731)
                                                value_732 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_728, value_731)
                                                value_733 = value_732
                                                value_734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_733,))
                                                _stmt_stack[-1].append(value_734)
                                                local_t2p_l146_e0c98ecf34_717.value = value_734
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_723()
                                    else:
                                        def value_735():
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
                                        value_735()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_736 = local_t2p_l146_e0c98ecf34_717.get()
                                    _stmt_stack[-1].append(value_736)
                                    value_737 = _Cell(value_736)
                                    _stmt_stack[-1].append(value_737)
                                    value_738 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_737)
                                    if value_738:
                                        def value_739():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_740 = _Cell("Array")
                                                        _stmt_stack[-1].append(value_740)
                                                        value_741 = _Cell(True)
                                                        _stmt_stack[-1].append(value_741)
                                                        value_742 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_740, value_741)
                                                        _stmt_stack[-1].append(value_742)
                                                        local_t2p_l147_f90dc91665_742 = value_742
                                                        _roots.scopes[-1].append(local_t2p_l147_f90dc91665_742)
                                                    with _roots.heap.statement_context:
                                                        value_744 = local_t2p_l147_f90dc91665_742
                                                        value_745 = _Cell(value_744)
                                                        _stmt_stack[-1].append(value_745)
                                                        value_746 = "isArray"
                                                        value_747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_746,))
                                                        _stmt_stack[-1].append(value_747)
                                                        value_748 = _Cell(value_747)
                                                        _stmt_stack[-1].append(value_748)
                                                        value_749 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_745, value_748)
                                                        _stmt_stack[-1].append(value_749)
                                                        local_t2p_l148_6d4368a803_749 = value_749
                                                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_749)
                                                    with _roots.heap.statement_context:
                                                        value_751 = local_t2p_l147_f90dc91665_742
                                                        value_752 = _Cell(value_751)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = local_t2p_l148_6d4368a803_749
                                                        value_754 = _Cell(value_753)
                                                        _stmt_stack[-1].append(value_754)
                                                        value_755 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_752, value_754)
                                                        _stmt_stack[-1].append(value_755)
                                                        local_t2p_l149_a3697c3e83_755 = value_755
                                                        _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_755)
                                                    value_757 = local_t2p_l149_a3697c3e83_755
                                                    value_758 = _Cell(value_757)
                                                    _stmt_stack[-1].append(value_758)
                                                    value_759 = local_t2p_l147_f90dc91665_742
                                                    value_760 = _Cell(value_759)
                                                    _stmt_stack[-1].append(value_760)
                                                    value_761 = local_t2p_l148_6d4368a803_749
                                                    value_762 = _Cell(value_761)
                                                    _stmt_stack[-1].append(value_762)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_763 = local_t2p_l91_73f9084c56_3.get()
                                                            _stmt_stack[-1].append(value_763)
                                                            value_764 = _Cell(value_763)
                                                            _stmt_stack[-1].append(value_764)
                                                            value_765 = _Cell("config")
                                                            _stmt_stack[-1].append(value_765)
                                                            value_766 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_764, value_765)
                                                            _stmt_stack[-1].append(value_766)
                                                            value_767 = _Cell(value_766)
                                                            _stmt_stack[-1].append(value_767)
                                                            value_768 = _roots.keep(_Vector([value_767], 1))
                                                            local_t2p_l150_e87f8ce08f_768 = _roots.bind(_Cell(value_768))
                                                        value_770 = _roots.keep(local_t2p_l150_e87f8ce08f_768)
                                                        value_771 = value_770
                                                    value_772 = _Cell(value_771)
                                                    _stmt_stack[-1].append(value_772)
                                                    value_773 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_758, value_760, value_762, value_772)
                                                    _stmt_stack[-1].append(value_773)
                                                    value_774 = value_773
                                                local_t2p_l146_e0c98ecf34_717.value = value_774
                                        value_739()
                                    else:
                                        def value_775():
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
                                        value_775()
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
                    value_776 = local_t2p_l146_e0c98ecf34_717.get()
                    _stmt_stack[-1].append(value_776)
                    value_777 = value_776
                value_778 = _Cell(value_777)
                _stmt_stack[-1].append(value_778)
                value_779 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_778)
                if value_779:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_780 = local_t2p_l91_73f9084c56_3.get()
                                _stmt_stack[-1].append(value_780)
                                value_781 = _Cell(value_780)
                                _stmt_stack[-1].append(value_781)
                                value_782 = _Cell("config")
                                _stmt_stack[-1].append(value_782)
                                value_783 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_781, value_782)
                                _stmt_stack[-1].append(value_783)
                                local_t2p_l151_9fc4f6207a_783 = value_783
                                _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_783)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_785 = local_t2p_l151_9fc4f6207a_783
                                value_786 = _Cell(value_785)
                                _stmt_stack[-1].append(value_786)
                                value_787 = "forEach"
                                value_788 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_787,))
                                _stmt_stack[-1].append(value_788)
                                value_789 = _Cell(value_788)
                                _stmt_stack[-1].append(value_789)
                                value_790 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_786, value_789)
                                _stmt_stack[-1].append(value_790)
                                local_t2p_l152_3241db987f_790 = value_790
                                _roots.scopes[-1].append(local_t2p_l152_3241db987f_790)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_792 = local_t2p_l151_9fc4f6207a_783
                                value_793 = _Cell(value_792)
                                _stmt_stack[-1].append(value_793)
                                value_794 = local_t2p_l152_3241db987f_790
                                value_795 = _Cell(value_794)
                                _stmt_stack[-1].append(value_795)
                                value_796 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_793, value_795)
                                _stmt_stack[-1].append(value_796)
                                local_t2p_l153_32630c5be0_796 = value_796
                                _roots.scopes[-1].append(local_t2p_l153_32630c5be0_796)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_798 = local_t2p_l153_32630c5be0_796
                            value_799 = _Cell(value_798)
                            _stmt_stack[-1].append(value_799)
                            value_800 = local_t2p_l151_9fc4f6207a_783
                            value_801 = _Cell(value_800)
                            _stmt_stack[-1].append(value_801)
                            value_802 = local_t2p_l152_3241db987f_790
                            value_803 = _Cell(value_802)
                            _stmt_stack[-1].append(value_803)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_804 = _Cell("")
                                    _stmt_stack[-1].append(value_804)
                                    value_805 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_805)
                                    value_806 = _Cell("")
                                    _stmt_stack[-1].append(value_806)
                                    value_807 = _Cell(False)
                                    _stmt_stack[-1].append(value_807)
                                    value_808 = _Cell(True)
                                    _stmt_stack[-1].append(value_808)
                                    value_809 = local_t2p_l92_887e886a3b_4.get()
                                    _stmt_stack[-1].append(value_809)
                                    value_810 = _Cell(value_809)
                                    _stmt_stack[-1].append(value_810)
                                    value_811 = local_t2p_l96_15cb31a92e_20.get()
                                    _stmt_stack[-1].append(value_811)
                                    value_812 = _Cell(value_811)
                                    _stmt_stack[-1].append(value_812)
                                    def value_813(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_814 = capture0.get()
                                            value_815 = _storage._copy_e18b50ad06c684(value_814, True)
                                            value_816 = _Cell(value_815)
                                            value_817 = capture1.get()
                                            value_818 = _Cell(value_817)
                                            return value_813(value_816, value_818)
                                        return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa), (state, capture0, capture1,))
                                    value_819 = _roots.keep(value_813(value_810, value_812))
                                    value_820 = _Cell(value_819)
                                    _stmt_stack[-1].append(value_820)
                                    value_821 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_804, value_805, value_806, value_807, value_808, value_820)
                                    _stmt_stack[-1].append(value_821)
                                    value_822 = _Cell(value_821)
                                    _stmt_stack[-1].append(value_822)
                                    value_823 = _roots.keep(_Vector([value_822], 1))
                                    local_t2p_l154_d6377fcd0c_823 = _roots.bind(_Cell(value_823))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_825 = _roots.keep(local_t2p_l154_d6377fcd0c_823)
                                value_826 = value_825
                            value_827 = _Cell(value_826)
                            _stmt_stack[-1].append(value_827)
                            value_828 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_799, value_801, value_803, value_827)
                            _stmt_stack[-1].append(value_828)
                            value_829 = value_828
                    except (_Return, _Thrown) as _stmt_error:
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
                value_830 = local_t2p_l96_15cb31a92e_20.get()
                _stmt_stack[-1].append(value_830)
                value_831 = _Cell(value_830)
                _stmt_stack[-1].append(value_831)
                value_832 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_831)
                _stmt_stack[-1].append(value_832)
                raise _Return(value_832)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_833 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_833)
                raise _Return(value_833)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5 = False
def fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5(state) -> None:
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5, unit_232313f05355, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_utils_ts_evalua_21dd96e062.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Function")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = "ctx"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        value_9 = _Cell(value_8)
                        value_10 = "expr"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = "\n  with (ctx) {\n    return eval(expr)\n  }\n"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_9, value_12, value_15], 3)
                        local_t2p_l155_a896252f35_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l155_a896252f35_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_6, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = state.global_vendor_loader_src_config_utils_ts_EntryV_d0d4ce3b22.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("EntryValidationError")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l156_cfe87aebb9_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("TypeError")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l157_50fb04dc1b_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("EntryValidationError")
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l156_cfe87aebb9_28
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l157_50fb04dc1b_32
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        def value_39(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_40 = capture0.get()
                                value_41 = _Cell(value_40)
                                value_42 = capture1.get()
                                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                                value_44 = _Cell(value_43)
                                return value_39(value_41, value_44)
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a), (state, capture0, capture1,))
                        value_45 = _roots.keep(value_39(value_36, value_38))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l157_50fb04dc1b_32
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_34, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l158_d72a5b5a82_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l158_d72a5b5a82_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("prototype")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l159_6525af1b89_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l159_6525af1b89_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l156_cfe87aebb9_28
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l158_d72a5b5a82_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l158_d72a5b5a82_49
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587 = False
def fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l160_dba3228c45_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l160_dba3228c45_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_d34d045cde = False
def fn_vendor_loader_src_config_utils_ts_t2p_mo_d34d045cde(state) -> None:
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_d34d045cde"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_d34d045cde, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_d34d045cde:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_d34d045cde = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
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
                value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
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
                value_7 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4 = False
def fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("evaluate")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("evaluate_175")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_a636a93cdb(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_a636a93cdb, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_a636a93cdb), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("interpolate")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("interpolate_396")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7(state)
                    def clone():
                        return value_14()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("isJsExpr")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("isJsExpr_831")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef(state)
                    def clone():
                        return value_23()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("formatLocation")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("formatLocation_1449")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd(state)
                    def clone():
                        return value_32()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("formatIssue")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("formatIssue_1885")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c(state)
                    def clone():
                        return value_41()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("formatIssues")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("formatIssues_2706")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22(state)
                    def clone():
                        return value_50()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("relocate")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("relocate_3270")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252(state)
                    def clone():
                        return value_59()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("EntryValidationError")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("EntryValidationError_3532")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_3bf45e5fc7(state)
                    def clone():
                        return value_68()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_3bf45e5fc7, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_3bf45e5fc7), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("validateOptions")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("validateOptions_4277")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc(state)
                    def clone():
                        return value_77()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81], 9))
                local_t2p_l161_56399994a4_82 = _roots.bind(_Cell(value_82))
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l161_56399994a4_82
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187 = False
def fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("valueMap")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l162_8080691cd2_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l162_8080691cd2_8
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9 = False
def fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_4eb57b44d9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l164_eedf7b2887_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l166_17780fbaaa_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l166_17780fbaaa_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_isJsEx_275fa759b9(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5 = True
    with state._heap.frame(state, (local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l168_b0cb593167_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l167_539316a31d_0.get()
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
                value_16 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_loader_src_config_utils_ts_interp_273233a626(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_277c4e6357 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_277c4e6357(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_277c4e6357"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_277c4e6357, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_277c4e6357:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_277c4e6357 = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("vendor_loader_src_config_utils_ts:396")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("interpolate")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5), (state, ))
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
                        value_19 = local_t2p_l171_a234491217_0.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l175_9a4619eb6b_4.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l176_e12fe5541c_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l176_e12fe5541c_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("interpolate")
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa(state, local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3, local_t2p_l181_d33c509333_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_cb7d5c49fa = True
    with state._heap.frame(state, (local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3, local_t2p_l181_d33c509333_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l177_6943ff4e80_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l181_d33c509333_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l178_3fae759af4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l179_3f91bb9e57_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l181_d33c509333_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_loader_src_config_utils_ts_t2p_fn_277c4e6357(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_a51f7ea5d4 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_a51f7ea5d4(state, local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, local_t2p_l186_9ff616a9ae_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_a51f7ea5d4"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_a51f7ea5d4, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_a51f7ea5d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_a51f7ea5d4 = True
    with state._heap.frame(state, (local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, local_t2p_l186_9ff616a9ae_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("vendor_loader_src_config_utils_ts:396")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("interpolate")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5), (state, ))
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
                        value_19 = local_t2p_l182_cadb927072_0.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l186_9ff616a9ae_4.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l187_a8ac76b31e_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l187_a8ac76b31e_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("interpolate")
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1d44f6eb6b = True
    with state._heap.frame(state, (local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l192_b4c235048b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l189_8a5c294126_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l190_f685e4f0ec_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l192_b4c235048b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_loader_src_config_utils_ts_t2p_fn_a51f7ea5d4(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b = True
    with state._heap.frame(state, (local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l194_cfeac37c04_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l196_c7afb23433_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l193_447a231ebb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l196_c7afb23433_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_format_99e723102c(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36 = True
    with state._heap.frame(state, (local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l198_da5bf2b888_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l200_41909c15b8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l200_41909c15b8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l200_41909c15b8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l200_41909c15b8_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_loader_src_config_utils_ts_format_d0dd41a69c(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_4fecfb43d3 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_4fecfb43d3(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_4fecfb43d3"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_4fecfb43d3, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_4fecfb43d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_4fecfb43d3 = True
    with state._heap.frame(state, (local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l205_1523613f66_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l206_5d7f623191_8 = value_8
                _roots.scopes[-1].append(local_t2p_l206_5d7f623191_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l206_5d7f623191_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("message")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l207_f203ca8f52_13 = value_13
                _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l206_5d7f623191_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("path")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l208_22c452a454_18 = value_18
                _roots.scopes[-1].append(local_t2p_l208_22c452a454_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("vendor_loader_src_config_utils_ts:1885")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("formatIssue")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(3.0)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_26()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_20, value_21, value_22, value_23, value_24, value_25, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l207_f203ca8f52_13
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        with _roots.heap.scope_context:
                            try:
                                value_35 = local_t2p_l201_6cec617665_0.get()
                                local_t2p_l209_724b6680cc_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l209_724b6680cc_35)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l209_724b6680cc_35
                            value_38 = value_37.tag
                            value_39 = value_38 == 0
                            value_40 = value_39
                            if not value_39:
                                value_41 = local_t2p_l209_724b6680cc_35
                                value_42 = value_41.tag
                                value_43 = value_42 == 1
                                value_40 = value_43
                            if value_40:
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_45)
                                value_44 = value_45
                            else:
                                value_46 = local_t2p_l209_724b6680cc_35
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = local_t2p_l208_22c452a454_18
                                        value_51 = _Cell(value_50)
                                        value_52 = _Vector([value_51], 1)
                                        local_t2p_l210_0f00f135c2_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_54 = _roots.keep(local_t2p_l210_0f00f135c2_52)
                                    value_55 = value_54
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell("locate")
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(True)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_47, value_49, value_56, value_57, value_58)
                                _stmt_stack[-1].append(value_59)
                                value_44 = value_59
                            value_60 = _roots.keep(value_44)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l208_22c452a454_18
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("length")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                        if value_67:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_69 = local_t2p_l208_22c452a454_18
                                            local_t2p_l211_804722c2e7_69 = value_69
                                            _roots.scopes[-1].append(local_t2p_l211_804722c2e7_69)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_71 = local_t2p_l211_804722c2e7_69
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = "map"
                                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_72, value_75)
                                            _stmt_stack[-1].append(value_76)
                                            local_t2p_l212_c44a312e45_76 = value_76
                                            _roots.scopes[-1].append(local_t2p_l212_c44a312e45_76)
                                        with _roots.heap.statement_context:
                                            value_78 = local_t2p_l211_804722c2e7_69
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = local_t2p_l212_c44a312e45_76
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_79, value_81)
                                            _stmt_stack[-1].append(value_82)
                                            local_t2p_l213_82c75efeee_82 = value_82
                                            _roots.scopes[-1].append(local_t2p_l213_82c75efeee_82)
                                        value_84 = local_t2p_l213_82c75efeee_82
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = local_t2p_l211_804722c2e7_69
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l212_c44a312e45_76
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        def value_90():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_91 = _Cell("String")
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _Cell(True)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = _roots.keep(_Vector([value_94], 1))
                                                    local_t2p_l214_0cab2ba1c0_95 = _roots.bind(_Cell(value_95))
                                                value_97 = _roots.keep(local_t2p_l214_0cab2ba1c0_95)
                                                value_98 = value_97
                                            return value_98
                                        value_99 = _roots.keep(value_90())
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_85, value_87, value_89, value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = value_101
                                    local_t2p_l215_d22d0faa12_102 = value_102
                                    _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l215_d22d0faa12_102
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = "join"
                                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_105, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    local_t2p_l216_8c17a7d239_109 = value_109
                                    _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l215_d22d0faa12_102
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l216_8c17a7d239_109
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_112, value_114)
                                    _stmt_stack[-1].append(value_115)
                                    local_t2p_l217_b4ca42f6f8_115 = value_115
                                    _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_117 = local_t2p_l217_b4ca42f6f8_115
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l215_d22d0faa12_102
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l216_8c17a7d239_109
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                with _roots.heap.scope_context:
                                    try:
                                        value_123 = "."
                                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                        value_125 = _Cell(value_124)
                                        value_126 = _Vector([value_125], 1)
                                        local_t2p_l218_d0778f7314_126 = _roots.bind(_Cell(value_126))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_128 = _roots.keep(local_t2p_l218_d0778f7314_126)
                                    value_129 = value_128
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_118, value_120, value_122, value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = value_131
                            value_68 = value_132
                        else:
                            value_133 = _Cell("undefined")
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(True)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_133, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_68 = value_135
                        value_136 = _Cell(value_68)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _roots.keep(_Vector([value_34, value_61, value_136], 3))
                        local_t2p_l219_02df5149c4_137 = _roots.bind(_Cell(value_137))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = _roots.keep(local_t2p_l219_02df5149c4_137)
                    value_140 = value_139
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("formatIssue")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(True)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_30, value_32, value_141, value_142, value_143)
                _stmt_stack[-1].append(value_144)
                _roots.operands[0].append(value_144)
                return value_144
            except (_Return, _Thrown) as _stmt_error:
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
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_145)
                return value_145
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_6308d343cf = True
    with state._heap.frame(state, (local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l220_e44eb8cb0e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l224_cf6aece5de_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l221_d6c300ab65_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l222_6f0d581dde_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l224_cf6aece5de_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_loader_src_config_utils_ts_t2p_fn_4fecfb43d3(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840 = True
    with state._heap.frame(state, (local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l226_6c9e9c148d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l228_6a7fb1bc94_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l225_a8efe57cb0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l228_6a7fb1bc94_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l228_6a7fb1bc94_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l228_6a7fb1bc94_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_loader_src_config_utils_ts_format_12bf09c9c1(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ct_6a4d6d769f = False
def fn_vendor_loader_src_config_utils_ts_t2p_ct_6a4d6d769f(state, local_t2p_l229_5aaa784563_0, local_t2p_l230_8e22a7c75d_1, local_t2p_l231_a364d5672e_2, local_t2p_l232_30d45adcf1_3, local_t2p_l233_e0ea624ee3_4) -> None:
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ct_6a4d6d769f"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ct_6a4d6d769f, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ct_6a4d6d769f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ct_6a4d6d769f = True
    with state._heap.frame(state, (local_t2p_l229_5aaa784563_0, local_t2p_l230_8e22a7c75d_1, local_t2p_l231_a364d5672e_2, local_t2p_l232_30d45adcf1_3, local_t2p_l233_e0ea624ee3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l231_a364d5672e_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l230_8e22a7c75d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("vendor_loader_src_config_utils_ts:2706")
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("formatIssues")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(3.0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        def value_16():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_16()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840), (state, ))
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
                            try:
                                value_23 = "invalid entry options"
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                                value_25 = _Cell(value_24)
                                value_26 = local_t2p_l232_30d45adcf1_3.get()
                                value_27 = _Cell(value_26)
                                value_28 = _Vector([value_25, value_27], 2)
                                local_t2p_l234_99f8724dff_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l234_99f8724dff_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("formatIssues")
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_20, value_22, value_32, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _roots.keep(_Vector([value_36], 1))
                        local_t2p_l235_26c22d455c_37 = _roots.bind(_Cell(value_37))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l235_26c22d455c_37)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l233_e0ea624ee3_4.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5(state, value_7, value_9, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l230_8e22a7c75d_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("issues")
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l232_30d45adcf1_3.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_46, value_47, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l230_8e22a7c75d_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("name")
                _stmt_stack[-1].append(value_53)
                value_54 = "EntryValidationError"
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_52, value_53, value_56)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a = False
def fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, local_t2p_l239_4a1fc9c484_3, local_t2p_l240_b2de68daa3_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_co_d06d7afb5a = True
    with state._heap.frame(state, (local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, local_t2p_l239_4a1fc9c484_3, local_t2p_l240_b2de68daa3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l236_fe30b3e5b5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l238_82cc8a8f4f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l237_c486ecb3d7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l239_4a1fc9c484_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l240_b2de68daa3_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_loader_src_config_utils_ts_t2p_ct_6a4d6d769f(state, value_7, value_9, value_11, value_16, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6 = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l242_b6edf2537f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l244_a1c0e986e2_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l241_ea025e53d8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l244_a1c0e986e2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_isPlai_36e057ebaa(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_d1bb7940b8 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_d1bb7940b8(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, local_t2p_l247_8ba40fafca_2, local_t2p_l248_babe08786a_3, local_t2p_l249_fdaedc4341_4, local_t2p_l250_56655f14ae_5, local_t2p_l251_ee109d0e5e_6, local_t2p_l252_8ef0626be3_7, local_t2p_l253_976a7ba71d_8):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_d1bb7940b8"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_d1bb7940b8, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_d1bb7940b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_d1bb7940b8 = True
    with state._heap.frame(state, (local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, local_t2p_l247_8ba40fafca_2, local_t2p_l248_babe08786a_3, local_t2p_l249_fdaedc4341_4, local_t2p_l250_56655f14ae_5, local_t2p_l251_ee109d0e5e_6, local_t2p_l252_8ef0626be3_7, local_t2p_l253_976a7ba71d_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l253_976a7ba71d_8.get()
                        local_t2p_l254_9eb1c5a67d_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l254_9eb1c5a67d_10
                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._equal_e18b50ad06c684(value_12, value_13)
                    if value_14:
                        value_16 = False
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_15 = value_17
                    else:
                        value_18 = local_t2p_l254_9eb1c5a67d_10
                        value_15 = value_18
                    value_19 = _roots.keep(value_15)
                local_t2p_l255_f3b5395029_19 = value_19
                _roots.scopes[-1].append(local_t2p_l255_f3b5395029_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("value")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l256_f6bd75e590_23 = value_23
                _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l256_f6bd75e590_23
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l245_2dbae27358_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l250_56655f14ae_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_32)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l256_f6bd75e590_23
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("undefined")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_37, value_41)
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l257_5f50f1db47_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l257_5f50f1db47_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                    if value_48:
                        value_50 = local_t2p_l257_5f50f1db47_44
                        value_49 = value_50
                    else:
                        value_51 = local_t2p_l256_f6bd75e590_23
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_54, value_56)
                        value_58 = value_57
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_49 = value_59
                    value_60 = _roots.keep(value_49)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                if value_62:
                    with _roots.heap.statement_context:
                        value_63 = local_t2p_l255_f3b5395029_19
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                        if value_65:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = local_t2p_l246_0cb76d6b74_1.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                        _stmt_stack[-1].append(value_68)
                                        local_t2p_l258_e93f55970c_68 = value_68
                                        _roots.scopes[-1].append(local_t2p_l258_e93f55970c_68)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_70 = local_t2p_l258_e93f55970c_68
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = "push"
                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        local_t2p_l259_a965fa378c_75 = value_75
                                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_75)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_77 = local_t2p_l258_e93f55970c_68
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l259_a965fa378c_75
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                                        _stmt_stack[-1].append(value_81)
                                        local_t2p_l260_14554628c3_81 = value_81
                                        _roots.scopes[-1].append(local_t2p_l260_14554628c3_81)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_83 = local_t2p_l260_14554628c3_81
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l258_e93f55970c_68
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l259_a965fa378c_75
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_89():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_90)
                                                        local_t2p_l261_2cf8e99793_90 = value_90
                                                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_90)
                                                    with _roots.heap.statement_context:
                                                        value_92 = local_t2p_l261_2cf8e99793_90
                                                        value_93 = _Cell(value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = _Cell("message")
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = ""
                                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = local_t2p_l250_56655f14ae_5.get()
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = " is required"
                                                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_101, value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_97, value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_93, value_94, value_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = local_t2p_l261_2cf8e99793_90
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell("path")
                                                        _stmt_stack[-1].append(value_112)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_113 = local_t2p_l250_56655f14ae_5.get()
                                                                value_114 = _Cell(value_113)
                                                                value_115 = _Vector([value_114], 1)
                                                                local_t2p_l262_1a84a42345_115 = _roots.bind(_Cell(value_115))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_117 = _roots.keep(local_t2p_l262_1a84a42345_115)
                                                            value_118 = value_117
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_111, value_112, value_121)
                                                    value_123 = local_t2p_l261_2cf8e99793_90
                                                    value_124 = value_123
                                                return value_124
                                            value_125 = _roots.keep(value_89())
                                            value_126 = _Cell(value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _roots.keep(_Vector([value_126], 1))
                                            local_t2p_l263_8a9df07565_127 = _roots.bind(_Cell(value_127))
                                        value_129 = _roots.keep(local_t2p_l263_8a9df07565_127)
                                        value_130 = value_129
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = value_132
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_134 = local_t2p_l252_8ef0626be3_7.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_138 = local_t2p_l256_f6bd75e590_23
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = _roots.keep(_Vector([value_141], 1))
                                local_t2p_l264_f5e4a8caf5_142 = _roots.bind(_Cell(value_142))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_144 = _roots.keep(local_t2p_l264_f5e4a8caf5_142)
                            value_145 = value_144
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell("valid")
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(True)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_135, value_137, value_146, value_147, value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_150)
                        value_152 = not (value_151)
                        value_153 = value_152
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_153,))
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_155)
                        if value_156:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_157 = local_t2p_l246_0cb76d6b74_1.get()
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                                        _stmt_stack[-1].append(value_159)
                                        local_t2p_l265_b22032509d_159 = value_159
                                        _roots.scopes[-1].append(local_t2p_l265_b22032509d_159)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_161 = local_t2p_l265_b22032509d_159
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = "push"
                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_162, value_165)
                                        _stmt_stack[-1].append(value_166)
                                        local_t2p_l266_fee92970db_166 = value_166
                                        _roots.scopes[-1].append(local_t2p_l266_fee92970db_166)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_168 = local_t2p_l265_b22032509d_159
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = local_t2p_l266_fee92970db_166
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_169, value_171)
                                        _stmt_stack[-1].append(value_172)
                                        local_t2p_l267_652bd99482_172 = value_172
                                        _roots.scopes[-1].append(local_t2p_l267_652bd99482_172)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_174 = local_t2p_l267_652bd99482_172
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = local_t2p_l265_b22032509d_159
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = local_t2p_l266_fee92970db_166
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_180():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_181 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_181)
                                                        local_t2p_l268_7121389634_181 = value_181
                                                        _roots.scopes[-1].append(local_t2p_l268_7121389634_181)
                                                    with _roots.heap.statement_context:
                                                        value_183 = local_t2p_l268_7121389634_181
                                                        value_184 = _Cell(value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell("message")
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = ""
                                                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = _Cell(value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = local_t2p_l250_56655f14ae_5.get()
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_190)
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_188, value_192)
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = " must be "
                                                        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = _Cell(value_196)
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = local_t2p_l251_ee109d0e5e_6.get()
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = _Cell(value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_199)
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = _Cell(value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = ""
                                                        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = _Cell(value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_201, value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = _Cell(value_205)
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_197, value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = _Cell(value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_194, value_208)
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = _Cell(value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_184, value_185, value_210)
                                                    with _roots.heap.statement_context:
                                                        value_212 = local_t2p_l268_7121389634_181
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = _Cell("path")
                                                        _stmt_stack[-1].append(value_214)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_215 = local_t2p_l250_56655f14ae_5.get()
                                                                value_216 = _Cell(value_215)
                                                                value_217 = _Vector([value_216], 1)
                                                                local_t2p_l269_2fffba3d24_217 = _roots.bind(_Cell(value_217))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_219 = _roots.keep(local_t2p_l269_2fffba3d24_217)
                                                            value_220 = value_219
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_213, value_214, value_223)
                                                    value_225 = local_t2p_l268_7121389634_181
                                                    value_226 = value_225
                                                return value_226
                                            value_227 = _roots.keep(value_180())
                                            value_228 = _Cell(value_227)
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = _roots.keep(_Vector([value_228], 1))
                                            local_t2p_l270_e75ef8568a_229 = _roots.bind(_Cell(value_229))
                                        value_231 = _roots.keep(local_t2p_l270_e75ef8568a_229)
                                        value_232 = value_231
                                    value_233 = _Cell(value_232)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_175, value_177, value_179, value_233)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = value_234
                        else:
                            pass
            try:
                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_236)
                return value_236
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3, local_t2p_l275_13f950b6f8_4, local_t2p_l276_55f02fefb6_5):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_12611e44e1 = True
    with state._heap.frame(state, (local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3, local_t2p_l275_13f950b6f8_4, local_t2p_l276_55f02fefb6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l271_bf8de92c10_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l272_de3e04135b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l276_55f02fefb6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l273_599ca134c8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l274_814c01004e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l276_55f02fefb6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l276_55f02fefb6_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l276_55f02fefb6_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l276_55f02fefb6_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(3.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_vendor_loader_src_config_utils_ts_t2p_fn_d1bb7940b8(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31, value_36)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_5906aa7655 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_5906aa7655(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_5906aa7655"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_5906aa7655, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_5906aa7655:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_5906aa7655 = True
    with state._heap.frame(state, (local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l280_ccb2842d97_3.get()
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
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_8f3e79168e = True
    with state._heap.frame(state, (local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l284_dfa7d30a39_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l281_864fd093f5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l282_eccd916f33_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l284_dfa7d30a39_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_t2p_fn_5906aa7655(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_025bbcfc46 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_025bbcfc46(state, local_t2p_l285_2425caa580_0, local_t2p_l286_8dc26dbca8_1, local_t2p_l287_01dde00aec_2, local_t2p_l288_8122bdc4d3_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_025bbcfc46"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_025bbcfc46, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_025bbcfc46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_025bbcfc46 = True
    with state._heap.frame(state, (local_t2p_l285_2425caa580_0, local_t2p_l286_8dc26dbca8_1, local_t2p_l287_01dde00aec_2, local_t2p_l288_8122bdc4d3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l288_8122bdc4d3_3.get()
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
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f(state, local_t2p_l289_4cb4af9464_0, local_t2p_l290_3751000242_1, local_t2p_l291_5809a249c8_2, local_t2p_l292_88a9b18506_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_f371205a8f = True
    with state._heap.frame(state, (local_t2p_l289_4cb4af9464_0, local_t2p_l290_3751000242_1, local_t2p_l291_5809a249c8_2, local_t2p_l292_88a9b18506_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l292_88a9b18506_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l289_4cb4af9464_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l290_3751000242_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l292_88a9b18506_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_t2p_fn_025bbcfc46(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3b68cc3100 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_3b68cc3100(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, local_t2p_l296_e9b6d1fa5b_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_3b68cc3100"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3b68cc3100, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3b68cc3100:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3b68cc3100 = True
    with state._heap.frame(state, (local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, local_t2p_l296_e9b6d1fa5b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l296_e9b6d1fa5b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "boolean"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad(state, local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, local_t2p_l299_75376850f1_2, local_t2p_l300_5837fcac6d_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_dbf2a9b7ad = True
    with state._heap.frame(state, (local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, local_t2p_l299_75376850f1_2, local_t2p_l300_5837fcac6d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l300_5837fcac6d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l297_2848b409cc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l298_485020c907_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l300_5837fcac6d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_t2p_fn_3b68cc3100(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_272990d723 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_272990d723(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_272990d723"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_272990d723, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_272990d723:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_272990d723 = True
    with state._heap.frame(state, (local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l304_f7bf752b09_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                        value_8 = value_7
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "boolean"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l305_b60955803d_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l305_b60955803d_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l305_b60955803d_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                    if value_20:
                        value_22 = local_t2p_l305_b60955803d_16
                        value_21 = value_22
                    else:
                        value_23 = _Cell("vendor_loader_src_config_utils_ts:831")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("isJsExpr")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(1.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        def value_29():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_29()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f), (state, ))
                        value_30 = _roots.keep(value_29())
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_23, value_24, value_25, value_26, value_27, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = local_t2p_l304_f7bf752b09_3.get()
                                value_37 = _Cell(value_36)
                                value_38 = _Vector([value_37], 1)
                                local_t2p_l306_e215249c92_38 = _roots.bind(_Cell(value_38))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = _roots.keep(local_t2p_l306_e215249c92_38)
                            value_41 = value_40
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("isJsExpr")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_33, value_35, value_42, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_21 = value_45
                    value_46 = _roots.keep(value_21)
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6(state, local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2, local_t2p_l310_3975a271aa_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ce2ad611c6 = True
    with state._heap.frame(state, (local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2, local_t2p_l310_3975a271aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l310_3975a271aa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l307_165bfd6498_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l308_3e54626ab3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l310_3975a271aa_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_t2p_fn_272990d723(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_135d413379 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_135d413379(state, local_t2p_l311_53ad2dc0e0_0, local_t2p_l312_ab6f8b126c_1, local_t2p_l313_f74b5ddcdd_2, local_t2p_l314_1c638b37ab_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_135d413379"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_135d413379, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_135d413379:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_135d413379 = True
    with state._heap.frame(state, (local_t2p_l311_53ad2dc0e0_0, local_t2p_l312_ab6f8b126c_1, local_t2p_l313_f74b5ddcdd_2, local_t2p_l314_1c638b37ab_3,)) as _roots:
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
                                value_5 = _Cell("Array")
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(True)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                                _stmt_stack[-1].append(value_7)
                                local_t2p_l315_124c45f2b1_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l315_124c45f2b1_7)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l315_124c45f2b1_7
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = "isArray"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l316_152145f1e3_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l316_152145f1e3_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l315_124c45f2b1_7
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l316_152145f1e3_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l317_421895d534_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l317_421895d534_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l317_421895d534_20
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l315_124c45f2b1_7
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l316_152145f1e3_14
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l314_1c638b37ab_3.get()
                                    value_29 = _Cell(value_28)
                                    value_30 = _Vector([value_29], 1)
                                    local_t2p_l318_9016ab678c_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l318_9016ab678c_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        local_t2p_l319_55f9447d0a_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l319_55f9447d0a_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                    if value_40:
                        value_42 = local_t2p_l319_55f9447d0a_36
                        value_41 = value_42
                    else:
                        value_43 = _Cell("vendor_loader_src_config_utils_ts:3758")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("isPlainObject")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(1.0)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(True)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(True)
                        _stmt_stack[-1].append(value_48)
                        def value_49():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_49()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_99976a08d6), (state, ))
                        value_50 = _roots.keep(value_49())
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_43, value_44, value_45, value_46, value_47, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = local_t2p_l314_1c638b37ab_3.get()
                                value_57 = _Cell(value_56)
                                value_58 = _Vector([value_57], 1)
                                local_t2p_l320_011cf9de93_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l320_011cf9de93_58)
                            value_61 = value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("isPlainObject")
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(True)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_53, value_55, value_62, value_63, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_41 = value_65
                    value_66 = _roots.keep(value_41)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60(state, local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_141f353b60 = True
    with state._heap.frame(state, (local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l324_b4cf9a5979_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l321_fbd27d887b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l322_de35ee4485_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l324_b4cf9a5979_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_utils_ts_t2p_fn_135d413379(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_7fde85dfd0 = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_7fde85dfd0(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3, local_t2p_l329_66e44cccec_4, local_t2p_l330_a7a556d2e6_5):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_7fde85dfd0"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_7fde85dfd0, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_7fde85dfd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_7fde85dfd0 = True
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3, local_t2p_l329_66e44cccec_4, local_t2p_l330_a7a556d2e6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l329_66e44cccec_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "string"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_21)
                        return value_21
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
                        value_22 = local_t2p_l325_70cef00322_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l331_04a0b96ad3_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l331_04a0b96ad3_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "push"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l332_2e8e5cea2c_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l331_04a0b96ad3_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l332_2e8e5cea2c_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l333_c4a0bbdee7_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l333_c4a0bbdee7_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l331_04a0b96ad3_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l332_2e8e5cea2c_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_45)
                                    local_t2p_l334_b526001ead_45 = value_45
                                    _roots.scopes[-1].append(local_t2p_l334_b526001ead_45)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l334_b526001ead_45
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("message")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = "inject."
                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l330_a7a556d2e6_5.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = " must be a string"
                                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_56, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_52, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_48, value_49, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l334_b526001ead_45
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell("path")
                                    _stmt_stack[-1].append(value_67)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_68 = "inject"
                                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                            value_70 = _Cell(value_69)
                                            value_71 = local_t2p_l330_a7a556d2e6_5.get()
                                            value_72 = _Cell(value_71)
                                            value_73 = _Vector([value_70, value_72], 2)
                                            local_t2p_l335_a902c26e78_73 = _roots.bind(_Cell(value_73))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_75 = _roots.keep(local_t2p_l335_a902c26e78_73)
                                        value_76 = value_75
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_66, value_67, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = local_t2p_l334_b526001ead_45
                                value_82 = value_81
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _roots.keep(_Vector([value_83], 1))
                            local_t2p_l336_38fbb941ca_84 = _roots.bind(_Cell(value_84))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_86 = _roots.keep(local_t2p_l336_38fbb941ca_84)
                        value_87 = value_86
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = value_89
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, local_t2p_l341_e05c5baa67_4):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_053ab4e12f = True
    with state._heap.frame(state, (local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, local_t2p_l341_e05c5baa67_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l337_e2a8cb9c5b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l341_e05c5baa67_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l338_73e917c1d2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l339_697156627f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l341_e05c5baa67_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l341_e05c5baa67_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_vendor_loader_src_config_utils_ts_t2p_fn_7fde85dfd0(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73(state, local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1, local_t2p_l344_14dfc5db96_2, local_t2p_l345_3f7dd99a61_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73 = True
    with state._heap.frame(state, (local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1, local_t2p_l344_14dfc5db96_2, local_t2p_l345_3f7dd99a61_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l343_a5205c3b57_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l345_3f7dd99a61_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l342_b343c6b969_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l345_3f7dd99a61_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l345_3f7dd99a61_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l345_3f7dd99a61_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_loader_src_config_utils_ts_valida_cbcba279c4(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3aaf07348c = False
def fn_vendor_loader_src_config_utils_ts_t2p_fn_3aaf07348c(state, local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_fn_3aaf07348c"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3aaf07348c, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3aaf07348c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_fn_3aaf07348c = True
    with state._heap.frame(state, (local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("vendor_loader_src_config_utils_ts:4277")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("validateOptions")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(2.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        def value_14():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_14()
                            return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73), (state, ))
                        value_15 = _roots.keep(value_14())
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = local_t2p_l351_b2d5fd1391_5.get()
                                value_22 = _Cell(value_21)
                                value_23 = local_t2p_l346_6915abd1f2_0.get()
                                value_24 = _Cell(value_23)
                                value_25 = True
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                                value_27 = _Cell(value_26)
                                value_28 = _Vector([value_22, value_24, value_27], 3)
                                local_t2p_l353_e7ab0aad91_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l353_e7ab0aad91_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("validateOptions")
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_32, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l354_3cc7795cc5_37 = _roots.bind(_Cell(value_37))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l354_3cc7795cc5_37.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(0.0)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_40, value_41)
                        local_t2p_l355_f589554cb5_42 = value_42
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_44 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_46 = local_t2p_l355_f589554cb5_42
                                            value_47 = value_46 >= 0.0
                                            value_48 = value_47
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_48:
                                            break
                                        try:
                                            def value_49():
                                                nonlocal local_t2p_l355_f589554cb5_42
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l354_3cc7795cc5_37.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = local_t2p_l355_f589554cb5_42
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_51, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        local_t2p_l356_bd67c8ae33_56 = value_56
                                                        _roots.scopes[-1].append(local_t2p_l356_bd67c8ae33_56)
                                                    with _roots.heap.statement_context:
                                                        value_58 = local_t2p_l356_bd67c8ae33_56
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell("message")
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_62)
                                                        local_t2p_l357_942e417ea2_63 = value_63
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l356_bd67c8ae33_56
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell("path")
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        local_t2p_l358_0a0b7adb78_68 = value_68
                                                        _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_68)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l347_8684e3be51_1.get()
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                local_t2p_l359_4d42653e51_72 = value_72
                                                                _roots.scopes[-1].append(local_t2p_l359_4d42653e51_72)
                                                            with _roots.heap.statement_context:
                                                                value_74 = local_t2p_l359_4d42653e51_72
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = "push"
                                                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                                                _stmt_stack[-1].append(value_77)
                                                                value_78 = _Cell(value_77)
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                                                                _stmt_stack[-1].append(value_79)
                                                                local_t2p_l360_0fb3d2e78f_79 = value_79
                                                                _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_79)
                                                            with _roots.heap.statement_context:
                                                                value_81 = local_t2p_l359_4d42653e51_72
                                                                value_82 = _Cell(value_81)
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = local_t2p_l360_0fb3d2e78f_79
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                                                                _stmt_stack[-1].append(value_85)
                                                                local_t2p_l361_5f6d7b4964_85 = value_85
                                                                _roots.scopes[-1].append(local_t2p_l361_5f6d7b4964_85)
                                                            value_87 = local_t2p_l361_5f6d7b4964_85
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = local_t2p_l359_4d42653e51_72
                                                            value_90 = _Cell(value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = local_t2p_l360_0fb3d2e78f_79
                                                            value_92 = _Cell(value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_93 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_93)
                                                                            local_t2p_l362_879b73cb89_93 = value_93
                                                                            _roots.scopes[-1].append(local_t2p_l362_879b73cb89_93)
                                                                        with _roots.heap.statement_context:
                                                                            value_95 = local_t2p_l362_879b73cb89_93
                                                                            value_96 = _Cell(value_95)
                                                                            _stmt_stack[-1].append(value_96)
                                                                            value_97 = _Cell("message")
                                                                            _stmt_stack[-1].append(value_97)
                                                                            value_98 = local_t2p_l357_942e417ea2_63
                                                                            value_99 = value_98
                                                                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                                                                            _stmt_stack[-1].append(value_100)
                                                                            value_101 = _Cell(value_100)
                                                                            _stmt_stack[-1].append(value_101)
                                                                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_101)
                                                                        with _roots.heap.statement_context:
                                                                            value_103 = local_t2p_l362_879b73cb89_93
                                                                            value_104 = _Cell(value_103)
                                                                            _stmt_stack[-1].append(value_104)
                                                                            value_105 = _Cell("path")
                                                                            _stmt_stack[-1].append(value_105)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_106 = _Vector([], 0)
                                                                                    local_t2p_l363_609a962c3d_106 = _roots.bind(_Cell(value_106))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_108 = local_t2p_l363_609a962c3d_106.get()
                                                                                    _stmt_stack[-1].append(value_108)
                                                                                    value_109 = "config"
                                                                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                                                                    _stmt_stack[-1].append(value_110)
                                                                                    value_111 = value_108.capacity
                                                                                    try:
                                                                                        value_108.cells.append(_Cell(value_110))
                                                                                        value_112 = len(value_108.cells)
                                                                                        value_108.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                                                                                        if value_108.capacity != value_111:
                                                                                            value_108.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                                with _roots.heap.statement_context:
                                                                                    value_113 = local_t2p_l363_609a962c3d_106.get()
                                                                                    _stmt_stack[-1].append(value_113)
                                                                                    value_114 = local_t2p_l352_a99d0414e6_6.get()
                                                                                    _stmt_stack[-1].append(value_114)
                                                                                    value_115 = value_113.capacity
                                                                                    try:
                                                                                        value_113.cells.append(_Cell(value_114))
                                                                                        value_116 = len(value_113.cells)
                                                                                        value_113.capacity = value_115 if value_116 <= value_115 else max(value_116, max(1, value_115 * 2))
                                                                                        if value_113.capacity != value_115:
                                                                                            value_113.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                                with _roots.heap.statement_context:
                                                                                    value_117 = _roots.keep(local_t2p_l363_609a962c3d_106)
                                                                                    value_118 = _Cell(value_117)
                                                                                    _stmt_stack[-1].append(value_118)
                                                                                    value_119 = local_t2p_l358_0a0b7adb78_68
                                                                                    value_120 = _Cell(value_119)
                                                                                    _stmt_stack[-1].append(value_120)
                                                                                    value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_118, value_120)
                                                                                value_122 = _roots.keep(local_t2p_l363_609a962c3d_106)
                                                                                value_123 = value_122
                                                                            value_124 = _Cell(value_123)
                                                                            _stmt_stack[-1].append(value_124)
                                                                            value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_124)
                                                                            _stmt_stack[-1].append(value_125)
                                                                            value_126 = _Cell(value_125)
                                                                            _stmt_stack[-1].append(value_126)
                                                                            value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_104, value_105, value_126)
                                                                        value_128 = local_t2p_l362_879b73cb89_93
                                                                        value_129 = value_128
                                                                    value_130 = _Cell(value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = _roots.keep(_Vector([value_130], 1))
                                                                    local_t2p_l364_986e6144f4_131 = _roots.bind(_Cell(value_131))
                                                                value_133 = _roots.keep(local_t2p_l364_986e6144f4_131)
                                                                value_134 = value_133
                                                            value_135 = _Cell(value_134)
                                                            _stmt_stack[-1].append(value_135)
                                                            value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_135)
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = value_136
                                            value_49()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_138():
                                                nonlocal local_t2p_l355_f589554cb5_42
                                                _stmt_stack.append([])
                                                try:
                                                    value_139 = local_t2p_l354_3cc7795cc5_37.get()
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = local_t2p_l355_f589554cb5_42
                                                    value_142 = value_141 + 1.0
                                                    value_143 = _Cell(value_142)
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_140, value_143)
                                                    local_t2p_l355_f589554cb5_42 = value_144
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_138()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_45:
                                if value_45.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l365_dc11485d25_144 = _roots.bind(_Cell(value_45.value))
                                        with _roots.heap.statement_context:
                                            value_146 = None
                                            try:
                                                try:
                                                    def value_148():
                                                        nonlocal local_t2p_l355_f589554cb5_42
                                                        with _roots.heap.statement_context:
                                                            value_149 = local_t2p_l354_3cc7795cc5_37.get()
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = _Cell(value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_150)
                                                    value_148()
                                                except _Thrown as value_147:
                                                    if value_147.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l366_a68c10f84e_151 = _roots.bind(_Cell(value_147.value))
                                                    else:
                                                        raise
                                            except BaseException as value_147:
                                                value_146 = value_147
                                            if not isinstance(value_146, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_146):
                                                        pass
                                                except BaseException as value_147:
                                                    value_146 = value_147
                                            if value_146 is not None:
                                                raise value_146
                                        _stmt_stack.append([])
                                        try:
                                            value_153 = local_t2p_l365_dc11485d25_144.get()
                                            _stmt_stack[-1].append(value_153)
                                            raise _Thrown("_exception_e18b50ad06c684", value_153, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                    _stmt_stack.append([])
                                    try:
                                        value_154 = local_t2p_l354_3cc7795cc5_37.get()
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_155)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_45:
                                value_44 = value_45
                        if value_44 is not None:
                            raise value_44
            _stmt_stack.append([])
            try:
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_157)
                raise _Return(value_157)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa(state, local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_a29c1084fa = True
    with state._heap.frame(state, (local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l367_14d9630820_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l368_362cc58a57_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l372_e9c71ca793_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l369_94f30f14f9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l370_2b87c65c33_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l372_e9c71ca793_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l372_e9c71ca793_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_vendor_loader_src_config_utils_ts_t2p_fn_3aaf07348c(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

def fn_vendor_loader_src_config_utils_ts_t2p_mo_c28ee1593d(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_c28ee1593d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_loader_src_config_utils_ts_t2p_ex_a636a93cdb(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_a636a93cdb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_utils_ts_evalua_21dd96e062.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_00e2e3fbf7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_utils_ts:396")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("interpolate")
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
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_b559fe84e5), (state, ))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef = False
def fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_3e6400a3ef = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_utils_ts:831")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isJsExpr")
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
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_74f7e7c96f), (state, ))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd = False
def fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_f3c20d2fbd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_utils_ts:1449")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("formatLocation")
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
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_9141a9812b), (state, ))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c = False
def fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_c05096360c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_utils_ts:1885")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("formatIssue")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_1bd24cbb36), (state, ))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_2ba9cdef22 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_utils_ts:2706")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("formatIssues")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_ee2e5a8840), (state, ))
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1(state, local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, local_t2p_l376_fb16f85676_3):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1 = True
    with state._heap.frame(state, (local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, local_t2p_l376_fb16f85676_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l374_9ec5c4477e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l376_fb16f85676_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l373_fd1ef3ff75_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l376_fb16f85676_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l376_fb16f85676_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l376_fb16f85676_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_loader_src_config_utils_ts_reloca_cac7c8eaf0(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252 = False
def fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_d3a2e63252 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_utils_ts:3270")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("relocate")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_ccb1ca27b1), (state, ))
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

def fn_vendor_loader_src_config_utils_ts_t2p_ex_3bf45e5fc7(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_3bf45e5fc7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_utils_ts_EntryV_d0d4ce3b22.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc = False
def fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_ex_5f01b287cc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_utils_ts:4277")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("validateOptions")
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
                        return fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_ca_b5ce2e9e73), (state, ))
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

_linked_fn_vendor_loader_src_config_utils_ts__initi_cdc6f49a55 = False
def fn_vendor_loader_src_config_utils_ts__initi_cdc6f49a55(state) -> None:
    "Generated function: fn_vendor_loader_src_config_utils_ts__initi_cdc6f49a55"
    global _linked_fn_vendor_loader_src_config_utils_ts__initi_cdc6f49a55, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts__initi_cdc6f49a55:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts__initi_cdc6f49a55 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_mo_e24883f587), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_mo_b3329b59c5), (state, ))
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
                value_10 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_mo_221e1d2ab4), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187, invoke, clone, state._function_code(fn_vendor_loader_src_config_utils_ts_t2p_mo_9258717187), (state, ))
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
                value_19 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/loader/src/config/utils.ts")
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

_linked_fn_vendor_loader_src_config_utils_ts_evalua_5a5a1988b4 = False
def fn_vendor_loader_src_config_utils_ts_evalua_5a5a1988b4(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_evalua_5a5a1988b4"
    global _linked_fn_vendor_loader_src_config_utils_ts_evalua_5a5a1988b4, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_evalua_5a5a1988b4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_evalua_5a5a1988b4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("evaluate")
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

_linked_fn_vendor_loader_src_config_utils_ts_EntryV_f21ae9696f = False
def fn_vendor_loader_src_config_utils_ts_EntryV_f21ae9696f(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_EntryV_f21ae9696f"
    global _linked_fn_vendor_loader_src_config_utils_ts_EntryV_f21ae9696f, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_EntryV_f21ae9696f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_EntryV_f21ae9696f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("EntryValidationError")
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

_linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_54238387d9 = False
def fn_vendor_loader_src_config_utils_ts_t2p_mo_54238387d9(state):
    "Generated function: fn_vendor_loader_src_config_utils_ts_t2p_mo_54238387d9"
    global _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_54238387d9, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_54238387d9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_utils_ts_t2p_mo_54238387d9 = True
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

def fn_vendor_loader_src_config_utils_ts__initi_3c378b34c4(state) -> None:
    "Generated function: fn_vendor_loader_src_config_utils_ts__initi_3c378b34c4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_loader_src_config_utils_ts__initi_cdc6f49a55(state)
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
