# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_swap_17a0261205 = False
def fn_vendor_loader_src_config_isolate_ts_swap_17a0261205(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_swap_17a0261205"
    global _linked_fn_vendor_loader_src_config_isolate_ts_swap_17a0261205, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_swap_17a0261205:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_swap_17a0261205 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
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
                                value_6 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(True)
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                                _stmt_stack[-1].append(value_8)
                                local_t2p_l6_67104717c4_8 = value_8
                                _roots.scopes[-1].append(local_t2p_l6_67104717c4_8)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l6_67104717c4_8
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = "ownKeys"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l7_cf2c831fd4_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_15)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l6_67104717c4_8
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l7_cf2c831fd4_15
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l8_73d7c64049_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = local_t2p_l8_73d7c64049_21
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l6_67104717c4_8
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l7_cf2c831fd4_15
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l4_683efe3e44_3.get()
                                    value_30 = _Cell(value_29)
                                    value_31 = _Vector([value_30], 1)
                                    local_t2p_l9_48b1474cb7_31 = _roots.bind(_Cell(value_31))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = _roots.keep(local_t2p_l9_48b1474cb7_31)
                                value_34 = value_33
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l10_bfb1783f2d_39 = _roots.bind(_Cell(value_39))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l10_bfb1783f2d_39.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(0.0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_42, value_43)
                        local_t2p_l11_3de17e38ad_44 = value_44
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_48 = local_t2p_l11_3de17e38ad_44
                                            value_49 = value_48 >= 0.0
                                            value_50 = value_49
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_50:
                                            break
                                        try:
                                            def value_51():
                                                nonlocal local_t2p_l11_3de17e38ad_44
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_52 = local_t2p_l10_bfb1783f2d_39.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = local_t2p_l11_3de17e38ad_44
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_53, value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        local_t2p_l12_ce5cecb714_56 = value_56
                                                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_56)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_58 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_58)
                                                                value_59 = _Cell(True)
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                local_t2p_l13_7c5e0b83ce_60 = value_60
                                                                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_60)
                                                            with _roots.heap.statement_context:
                                                                value_62 = local_t2p_l13_7c5e0b83ce_60
                                                                value_63 = _Cell(value_62)
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = "deleteProperty"
                                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = _Cell(value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                local_t2p_l14_1e0578a88a_67 = value_67
                                                                _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_67)
                                                            with _roots.heap.statement_context:
                                                                value_69 = local_t2p_l13_7c5e0b83ce_60
                                                                value_70 = _Cell(value_69)
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = local_t2p_l14_1e0578a88a_67
                                                                value_72 = _Cell(value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                local_t2p_l15_c11a0aeb31_73 = value_73
                                                                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_73)
                                                            value_75 = local_t2p_l15_c11a0aeb31_73
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = local_t2p_l13_7c5e0b83ce_60
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = local_t2p_l14_1e0578a88a_67
                                                            value_80 = _Cell(value_79)
                                                            _stmt_stack[-1].append(value_80)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_81 = local_t2p_l4_683efe3e44_3.get()
                                                                    value_82 = _Cell(value_81)
                                                                    value_83 = local_t2p_l12_ce5cecb714_56
                                                                    value_84 = _Cell(value_83)
                                                                    value_85 = _Vector([value_82, value_84], 2)
                                                                    local_t2p_l16_0ee134e0ea_85 = _roots.bind(_Cell(value_85))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_87 = _roots.keep(local_t2p_l16_0ee134e0ea_85)
                                                                value_88 = value_87
                                                            value_89 = _Cell(value_88)
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = value_90
                                            value_51()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_92():
                                                nonlocal local_t2p_l11_3de17e38ad_44
                                                _stmt_stack.append([])
                                                try:
                                                    value_93 = local_t2p_l10_bfb1783f2d_39.get()
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = local_t2p_l11_3de17e38ad_44
                                                    value_96 = value_95 + 1.0
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_94, value_97)
                                                    local_t2p_l11_3de17e38ad_44 = value_98
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_92()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_47:
                                if value_47.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l17_abcbcd630c_98 = _roots.bind(_Cell(value_47.value))
                                        with _roots.heap.statement_context:
                                            value_100 = None
                                            try:
                                                try:
                                                    def value_102():
                                                        nonlocal local_t2p_l11_3de17e38ad_44
                                                        with _roots.heap.statement_context:
                                                            value_103 = local_t2p_l10_bfb1783f2d_39.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_104)
                                                    value_102()
                                                except _Thrown as value_101:
                                                    if value_101.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l18_8601e4b9fd_105 = _roots.bind(_Cell(value_101.value))
                                                    else:
                                                        raise
                                            except BaseException as value_101:
                                                value_100 = value_101
                                            if not isinstance(value_100, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_100):
                                                        pass
                                                except BaseException as value_101:
                                                    value_100 = value_101
                                            if value_100 is not None:
                                                raise value_100
                                        _stmt_stack.append([])
                                        try:
                                            value_107 = local_t2p_l17_abcbcd630c_98.get()
                                            _stmt_stack[-1].append(value_107)
                                            raise _Thrown("_exception_e18b50ad06c684", value_107, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_47:
                            value_46 = value_47
                        if not isinstance(value_46, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_46):
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = local_t2p_l10_bfb1783f2d_39.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_109)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_47:
                                value_46 = value_47
                        if value_46 is not None:
                            raise value_46
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_111 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(True)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_111, value_112)
                                _stmt_stack[-1].append(value_113)
                                local_t2p_l19_4c1a73dcb3_113 = value_113
                                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_113)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_115 = local_t2p_l19_4c1a73dcb3_113
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = "ownKeys"
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_116, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l20_414de710bd_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l20_414de710bd_120)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l19_4c1a73dcb3_113
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l20_414de710bd_120
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_123, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l21_5df930dc86_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_126)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = local_t2p_l21_5df930dc86_126
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l19_4c1a73dcb3_113
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l20_414de710bd_120
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_134 = local_t2p_l5_b0cb50bf84_4.get()
                                            local_t2p_l22_ac72df1520_134 = value_134
                                            _roots.scopes[-1].append(local_t2p_l22_ac72df1520_134)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_136 = local_t2p_l22_ac72df1520_134
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                                        if value_138:
                                            value_140 = local_t2p_l22_ac72df1520_134
                                            value_139 = value_140
                                        else:
                                            def value_141():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_142 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_142)
                                                        local_t2p_l23_70c7383ef8_142 = value_142
                                                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_142)
                                                    value_144 = local_t2p_l23_70c7383ef8_142
                                                    value_145 = value_144
                                                return value_145
                                            value_146 = _roots.keep(value_141())
                                            value_139 = value_146
                                        value_147 = _roots.keep(value_139)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _roots.keep(_Vector([value_148], 1))
                                    local_t2p_l24_80c640f929_149 = _roots.bind(_Cell(value_149))
                                value_151 = _roots.keep(local_t2p_l24_80c640f929_149)
                                value_152 = value_151
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_129, value_131, value_133, value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = value_154
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l25_e68f9c066f_157 = _roots.bind(_Cell(value_157))
                    _stmt_stack.append([])
                    try:
                        value_159 = local_t2p_l25_e68f9c066f_157.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(0.0)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_160, value_161)
                        local_t2p_l26_3953cfda15_162 = value_162
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_164 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_166 = local_t2p_l26_3953cfda15_162
                                            value_167 = value_166 >= 0.0
                                            value_168 = value_167
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_168:
                                            break
                                        try:
                                            def value_169():
                                                nonlocal local_t2p_l26_3953cfda15_162
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_170 = local_t2p_l25_e68f9c066f_157.get()
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = _Cell(value_170)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = local_t2p_l26_3953cfda15_162
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_171, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        local_t2p_l27_bbe1d21ecf_174 = value_174
                                                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_174)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_176 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_176)
                                                                value_177 = _Cell(True)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_176, value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                local_t2p_l28_fa5f01525c_178 = value_178
                                                                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_178)
                                                            with _roots.heap.statement_context:
                                                                value_180 = local_t2p_l28_fa5f01525c_178
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = "defineProperty"
                                                                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _Cell(value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_181, value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                local_t2p_l29_4c5d1997b2_185 = value_185
                                                                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_185)
                                                            with _roots.heap.statement_context:
                                                                value_187 = local_t2p_l28_fa5f01525c_178
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = local_t2p_l29_4c5d1997b2_185
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_188, value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                local_t2p_l30_f4b3324412_191 = value_191
                                                                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_191)
                                                            value_193 = local_t2p_l30_f4b3324412_191
                                                            value_194 = _Cell(value_193)
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = local_t2p_l28_fa5f01525c_178
                                                            value_196 = _Cell(value_195)
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = local_t2p_l29_4c5d1997b2_185
                                                            value_198 = _Cell(value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_199 = local_t2p_l4_683efe3e44_3.get()
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = _Cell(value_199)
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = local_t2p_l27_bbe1d21ecf_174
                                                                    value_202 = _Cell(value_201)
                                                                    _stmt_stack[-1].append(value_202)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_203 = _Cell("Reflect")
                                                                            _stmt_stack[-1].append(value_203)
                                                                            value_204 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_203, value_204)
                                                                            _stmt_stack[-1].append(value_205)
                                                                            local_t2p_l31_c45a39a612_205 = value_205
                                                                            _roots.scopes[-1].append(local_t2p_l31_c45a39a612_205)
                                                                        with _roots.heap.statement_context:
                                                                            value_207 = local_t2p_l31_c45a39a612_205
                                                                            value_208 = _Cell(value_207)
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = "getOwnPropertyDescriptor"
                                                                            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_208, value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            local_t2p_l32_adacdc6612_212 = value_212
                                                                            _roots.scopes[-1].append(local_t2p_l32_adacdc6612_212)
                                                                        with _roots.heap.statement_context:
                                                                            value_214 = local_t2p_l31_c45a39a612_205
                                                                            value_215 = _Cell(value_214)
                                                                            _stmt_stack[-1].append(value_215)
                                                                            value_216 = local_t2p_l32_adacdc6612_212
                                                                            value_217 = _Cell(value_216)
                                                                            _stmt_stack[-1].append(value_217)
                                                                            value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_215, value_217)
                                                                            _stmt_stack[-1].append(value_218)
                                                                            local_t2p_l33_2273933e52_218 = value_218
                                                                            _roots.scopes[-1].append(local_t2p_l33_2273933e52_218)
                                                                        value_220 = local_t2p_l33_2273933e52_218
                                                                        value_221 = _Cell(value_220)
                                                                        _stmt_stack[-1].append(value_221)
                                                                        value_222 = local_t2p_l31_c45a39a612_205
                                                                        value_223 = _Cell(value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = local_t2p_l32_adacdc6612_212
                                                                        value_225 = _Cell(value_224)
                                                                        _stmt_stack[-1].append(value_225)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_226 = local_t2p_l5_b0cb50bf84_4.get()
                                                                                value_227 = _Cell(value_226)
                                                                                value_228 = local_t2p_l27_bbe1d21ecf_174
                                                                                value_229 = _Cell(value_228)
                                                                                value_230 = _Vector([value_227, value_229], 2)
                                                                                local_t2p_l34_ff37ecc8ca_230 = _roots.bind(_Cell(value_230))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_232 = _roots.keep(local_t2p_l34_ff37ecc8ca_230)
                                                                            value_233 = value_232
                                                                        value_234 = _Cell(value_233)
                                                                        _stmt_stack[-1].append(value_234)
                                                                        value_235 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_221, value_223, value_225, value_234)
                                                                        _stmt_stack[-1].append(value_235)
                                                                        value_236 = value_235
                                                                    value_237 = _Cell(value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    value_238 = _roots.keep(_Vector([value_200, value_202, value_237], 3))
                                                                    local_t2p_l35_b2aa569bbd_238 = _roots.bind(_Cell(value_238))
                                                                value_240 = _roots.keep(local_t2p_l35_b2aa569bbd_238)
                                                                value_241 = value_240
                                                            value_242 = _Cell(value_241)
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_194, value_196, value_198, value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = value_243
                                            value_169()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_245():
                                                nonlocal local_t2p_l26_3953cfda15_162
                                                _stmt_stack.append([])
                                                try:
                                                    value_246 = local_t2p_l25_e68f9c066f_157.get()
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = local_t2p_l26_3953cfda15_162
                                                    value_249 = value_248 + 1.0
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_247, value_250)
                                                    local_t2p_l26_3953cfda15_162 = value_251
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_245()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_165:
                                if value_165.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l36_817f2a98e4_251 = _roots.bind(_Cell(value_165.value))
                                        with _roots.heap.statement_context:
                                            value_253 = None
                                            try:
                                                try:
                                                    def value_255():
                                                        nonlocal local_t2p_l26_3953cfda15_162
                                                        with _roots.heap.statement_context:
                                                            value_256 = local_t2p_l25_e68f9c066f_157.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_257)
                                                    value_255()
                                                except _Thrown as value_254:
                                                    if value_254.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l37_91a9f6584d_258 = _roots.bind(_Cell(value_254.value))
                                                    else:
                                                        raise
                                            except BaseException as value_254:
                                                value_253 = value_254
                                            if not isinstance(value_253, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_253):
                                                        pass
                                                except BaseException as value_254:
                                                    value_253 = value_254
                                            if value_253 is not None:
                                                raise value_253
                                        _stmt_stack.append([])
                                        try:
                                            value_260 = local_t2p_l36_817f2a98e4_251.get()
                                            _stmt_stack[-1].append(value_260)
                                            raise _Thrown("_exception_e18b50ad06c684", value_260, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_165:
                            value_164 = value_165
                        if not isinstance(value_164, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_164):
                                    _stmt_stack.append([])
                                    try:
                                        value_261 = local_t2p_l25_e68f9c066f_157.get()
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = _Cell(value_261)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_262)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_165:
                                value_164 = value_165
                        if value_164 is not None:
                            raise value_164
            _stmt_stack.append([])
            try:
                value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_264)
                raise _Return(value_264)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_isol_236ee85361 = False
def fn_vendor_loader_src_config_isolate_ts_isol_236ee85361(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_isol_236ee85361"
    global _linked_fn_vendor_loader_src_config_isolate_ts_isol_236ee85361, unit_22d61b347086, unit_4d89f1d7a209, unit_51fda80c043a, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_b9779561961f, unit_d79bc5f7d0bd, unit_dde71f1f5d0a, unit_ea9546d6fc02, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_isol_236ee85361:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_isol_236ee85361 = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("access")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l42_cf6373f4d7_7 = value_7
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l42_cf6373f4d7_7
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
                value_14 = _Cell("realms")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l43_afdf41e8b9_16 = value_16
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("delims")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l44_98e87f3811_20 = value_20
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l42_cf6373f4d7_7
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("access")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l43_afdf41e8b9_16
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__da07aa63b7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__da07aa63b7, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__da07aa63b7), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_24, value_25, value_26, value_27, value_28, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_23, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l43_afdf41e8b9_16
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = _Cell("Object")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l45_43479e4ff3_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l45_43479e4ff3_43
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = "create"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l46_1d7e83e9bb_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l45_43479e4ff3_43
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l46_1d7e83e9bb_50
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l47_e24738c294_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = local_t2p_l47_e24738c294_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l45_43479e4ff3_43
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l46_1d7e83e9bb_50
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    with _roots.heap.scope_context:
                        try:
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_65 = _Cell(value_64)
                            value_66 = _Vector([value_65], 1)
                            local_t2p_l48_6e13c3f6c3_66 = _roots.bind(_Cell(value_66))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l48_6e13c3f6c3_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l44_98e87f3811_20
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_77 = _Cell("Object")
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(True)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l49_dfa465f779_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l49_dfa465f779_79
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = "create"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_82, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l50_a93244f920_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l49_dfa465f779_79
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l50_a93244f920_86
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_89, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l51_495981ac44_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_92)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = local_t2p_l51_495981ac44_92
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = local_t2p_l49_dfa465f779_79
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l50_a93244f920_86
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    with _roots.heap.scope_context:
                        try:
                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_101 = _Cell(value_100)
                            value_102 = _Vector([value_101], 1)
                            local_t2p_l52_4223434bf1_102 = _roots.bind(_Cell(value_102))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_104 = _roots.keep(local_t2p_l52_4223434bf1_102)
                        value_105 = value_104
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_95, value_97, value_99, value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = value_107
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_111 = local_t2p_l41_2e65edf862_3.get()
                        local_t2p_l53_5fc9cb59f5_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_111)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_113 = local_t2p_l53_5fc9cb59f5_111
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = "on"
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                        _stmt_stack[-1].append(value_118)
                        local_t2p_l54_0591951947_118 = value_118
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l53_5fc9cb59f5_111
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l54_0591951947_118
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                        _stmt_stack[-1].append(value_124)
                        local_t2p_l55_88de113ff7_124 = value_124
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = local_t2p_l55_88de113ff7_124
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = local_t2p_l53_5fc9cb59f5_111
                    value_129 = _Cell(value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = local_t2p_l54_0591951947_118
                    value_131 = _Cell(value_130)
                    _stmt_stack[-1].append(value_131)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_132 = "loader/entry-init"
                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell("")
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(1.0)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell("")
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(False)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(True)
                            _stmt_stack[-1].append(value_139)
                            def value_140():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__dcfeeb6b9c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_140()
                                return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__dcfeeb6b9c, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__dcfeeb6b9c), (state, ))
                            value_141 = _roots.keep(value_140())
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_135, value_136, value_137, value_138, value_139, value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _roots.keep(_Vector([value_134, value_144], 2))
                            local_t2p_l56_3eec12e389_145 = _roots.bind(_Cell(value_145))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_147 = _roots.keep(local_t2p_l56_3eec12e389_145)
                        value_148 = value_147
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = value_150
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_152 = local_t2p_l41_2e65edf862_3.get()
                        local_t2p_l57_b6d032597d_152 = value_152
                        _roots.scopes[-1].append(local_t2p_l57_b6d032597d_152)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l57_b6d032597d_152
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = "on"
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_155, value_158)
                        _stmt_stack[-1].append(value_159)
                        local_t2p_l58_6c79e4146d_159 = value_159
                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l57_b6d032597d_152
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = local_t2p_l58_6c79e4146d_159
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_162, value_164)
                        _stmt_stack[-1].append(value_165)
                        local_t2p_l59_1390630493_165 = value_165
                        _roots.scopes[-1].append(local_t2p_l59_1390630493_165)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_167 = local_t2p_l59_1390630493_165
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = local_t2p_l57_b6d032597d_152
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = local_t2p_l58_6c79e4146d_159
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_173 = "loader/patch-context"
                            value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell("")
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(2.0)
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l41_2e65edf862_3.get()
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = local_t2p_l44_98e87f3811_20
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l42_cf6373f4d7_7
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            def value_184(capture0, capture1, capture2):
                                def invoke(argument3, argument4):
                                    return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__f5740fc0e1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_185 = capture0.get()
                                    value_186 = _storage._copy_e18b50ad06c684(value_185, True)
                                    value_187 = _Cell(value_186)
                                    value_188 = capture1.get()
                                    value_189 = _Cell(value_188)
                                    value_190 = capture2.get()
                                    value_191 = _Cell(value_190)
                                    return value_184(value_187, value_189, value_191)
                                return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__f5740fc0e1, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__f5740fc0e1), (state, capture0, capture1, capture2,))
                            value_192 = _roots.keep(value_184(value_179, value_181, value_183))
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_176, value_177, value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = _roots.keep(_Vector([value_175, value_195], 2))
                            local_t2p_l60_9f8a8b22eb_196 = _roots.bind(_Cell(value_196))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_198 = _roots.keep(local_t2p_l60_9f8a8b22eb_196)
                        value_199 = value_198
                    value_200 = _Cell(value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_168, value_170, value_172, value_200)
                    _stmt_stack[-1].append(value_201)
                    value_202 = value_201
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_203 = local_t2p_l41_2e65edf862_3.get()
                        local_t2p_l61_2f58a2b6a6_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_203)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l61_2f58a2b6a6_203
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = "on"
                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_206, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l62_b3013a9588_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_210)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l61_2f58a2b6a6_203
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l62_b3013a9588_210
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_213, value_215)
                        _stmt_stack[-1].append(value_216)
                        local_t2p_l63_db453540ac_216 = value_216
                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_216)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_218 = local_t2p_l63_db453540ac_216
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = local_t2p_l61_2f58a2b6a6_203
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = local_t2p_l62_b3013a9588_210
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_224 = "loader/partial-dispose"
                            value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell("")
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(3.0)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell("")
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(False)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell(True)
                            _stmt_stack[-1].append(value_231)
                            value_232 = local_t2p_l41_2e65edf862_3.get()
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l43_afdf41e8b9_16
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            def value_236(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__47b25ba257(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_237 = capture0.get()
                                    value_238 = _storage._copy_e18b50ad06c684(value_237, True)
                                    value_239 = _Cell(value_238)
                                    value_240 = capture1.get()
                                    value_241 = _Cell(value_240)
                                    return value_236(value_239, value_241)
                                return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__47b25ba257, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__47b25ba257), (state, capture0, capture1,))
                            value_242 = _roots.keep(value_236(value_233, value_235))
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_227, value_228, value_229, value_230, value_231, value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = _roots.keep(_Vector([value_226, value_245], 2))
                            local_t2p_l64_adcd6ff785_246 = _roots.bind(_Cell(value_246))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_248 = _roots.keep(local_t2p_l64_adcd6ff785_246)
                        value_249 = value_248
                    value_250 = _Cell(value_249)
                    _stmt_stack[-1].append(value_250)
                    value_251 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_219, value_221, value_223, value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = value_251
            except (_Return, _Thrown) as _stmt_error:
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
                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_253)
                return value_253
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ff3daf7132 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ff3daf7132(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ff3daf7132"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ff3daf7132, unit_1ff4e8910549, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ff3daf7132:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ff3daf7132 = True
    with state._heap.frame(state, (local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l93_bae8f70828_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l94_457d2acd90_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l95_83189293b8_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l95_83189293b8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__416526537d(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__5aca07d979 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__5aca07d979(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__5aca07d979"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5aca07d979, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5aca07d979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5aca07d979 = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = "#"
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l123_b768544202_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("entry")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("options")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("id")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_6, value_17)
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
            try:
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d2aa4e449a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d2aa4e449a(state, local_t2p_l314_1c638b37ab_0, local_t2p_l315_124c45f2b1_1, local_t2p_l316_152145f1e3_2, local_t2p_l317_421895d534_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d2aa4e449a"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d2aa4e449a, unit_4d89f1d7a209, unit_85a185a4b744, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_ea9546d6fc02, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d2aa4e449a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d2aa4e449a = True
    with state._heap.frame(state, (local_t2p_l314_1c638b37ab_0, local_t2p_l315_124c45f2b1_1, local_t2p_l316_152145f1e3_2, local_t2p_l317_421895d534_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l314_1c638b37ab_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("reflect")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l318_9016ab678c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l318_9016ab678c_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l318_9016ab678c_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "notify"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l319_55f9447d0a_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l318_9016ab678c_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l319_55f9447d0a_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l320_011cf9de93_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l320_011cf9de93_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l320_011cf9de93_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l318_9016ab678c_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l319_55f9447d0a_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = _Cell("Object")
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(True)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l321_fbd27d887b_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l321_fbd27d887b_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = "keys"
                                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l322_de35ee4485_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l322_de35ee4485_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l321_fbd27d887b_31
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l322_de35ee4485_38
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l323_ed570822ba_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l323_ed570822ba_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l323_ed570822ba_44
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l321_fbd27d887b_31
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l322_de35ee4485_38
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = local_t2p_l317_421895d534_3.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell("diff_2908")
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_53, value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _roots.keep(_Vector([value_56], 1))
                                        local_t2p_l324_b4cf9a5979_57 = _roots.bind(_Cell(value_57))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_59 = _roots.keep(local_t2p_l324_b4cf9a5979_57)
                                    value_60 = value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = value_62
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell("")
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(2.0)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell("")
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(False)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(True)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l315_124c45f2b1_1.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l317_421895d534_3.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("diff_2908")
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_73, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            def value_77(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_78 = capture0.get()
                                    value_79 = _Cell(value_78)
                                    value_80 = capture1.get()
                                    value_81 = _Cell(value_80)
                                    return value_77(value_79, value_81)
                                return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e), (state, capture0, capture1,))
                            value_82 = _roots.keep(value_77(value_71, value_76))
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_65, value_66, value_67, value_68, value_69, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _roots.keep(_Vector([value_64, value_85], 2))
                            local_t2p_l325_70cef00322_86 = _roots.bind(_Cell(value_86))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = _roots.keep(local_t2p_l325_70cef00322_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = value_91
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l317_421895d534_3.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l314_1c638b37ab_0.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l315_124c45f2b1_1.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l316_152145f1e3_2.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                def value_101(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2cc793cc0f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_102 = capture0.get()
                        value_103 = _storage._copy_e18b50ad06c684(value_102, True)
                        value_104 = _Cell(value_103)
                        value_105 = capture1.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture2.get()
                        value_108 = _Cell(value_107)
                        return value_101(value_104, value_106, value_108)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2cc793cc0f, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2cc793cc0f), (state, capture0, capture1, capture2,))
                value_109 = _roots.keep(value_101(value_96, value_98, value_100))
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_94, value_110)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__5c00760cc0 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__5c00760cc0(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, local_t2p_l328_670452ffce_2, local_t2p_l329_66e44cccec_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__5c00760cc0"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5c00760cc0, unit_a28d0c353178, unit_ac73ed8aef22, unit_b9779561961f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5c00760cc0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5c00760cc0 = True
    with state._heap.frame(state, (local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, local_t2p_l328_670452ffce_2, local_t2p_l329_66e44cccec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l329_66e44cccec_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("impl_4236")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l330_a7a556d2e6_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = "isolate"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        local_t2p_l331_04a0b96ad3_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l329_66e44cccec_3.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("symbol2_4175")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l332_2e8e5cea2c_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l330_a7a556d2e6_8
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l331_04a0b96ad3_11
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l332_2e8e5cea2c_16
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_19, value_21, value_23, value_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_26 = local_t2p_l332_2e8e5cea2c_16
                        value_27 = value_26
                    value_28 = _roots.keep(value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l329_66e44cccec_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l326_c078a6d1d4_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l327_e6eb69a503_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l328_670452ffce_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture1.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture2.get()
                        value_44 = _Cell(value_43)
                        return value_37(value_40, value_42, value_44)
                    return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7), (state, capture0, capture1, capture2,))
                value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__54f4522797 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__54f4522797(state, local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1, local_t2p_l354_3cc7795cc5_2, local_t2p_l355_f589554cb5_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__54f4522797"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__54f4522797, unit_1ff4e8910549, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__54f4522797:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__54f4522797 = True
    with state._heap.frame(state, (local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1, local_t2p_l354_3cc7795cc5_2, local_t2p_l355_f589554cb5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l355_f589554cb5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l355_f589554cb5_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("flag1_4184")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l355_f589554cb5_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("flag2_4191")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l356_bd67c8ae33_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_21 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_21:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_22 = local_t2p_l356_bd67c8ae33_19.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                                    if value_24:
                                        def value_25():
                                            with _roots.heap.statement_context:
                                                value_26 = local_t2p_l355_f589554cb5_3.get()
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell(value_26)
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = _Cell("impl_4236")
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_27, value_28)
                                                _stmt_stack[-1].append(value_29)
                                                local_t2p_l356_bd67c8ae33_19.value = value_29
                                        value_25()
                                    else:
                                        def value_30():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_30()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l356_bd67c8ae33_19.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                                    if value_33:
                                        def value_34():
                                            with _roots.heap.statement_context:
                                                value_35 = local_t2p_l355_f589554cb5_3.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = _Cell(value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell("entry_2600")
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _Cell(value_38)
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell("ctx")
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell("reflect")
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell("store")
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l355_f589554cb5_3.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = _Cell("symbol2_4175")
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_50, value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _Cell(value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_48, value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                                                value_57 = not (value_56)
                                                value_58 = value_57
                                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                                                _stmt_stack[-1].append(value_59)
                                                local_t2p_l356_bd67c8ae33_19.value = value_59
                                        value_34()
                                    else:
                                        def value_60():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_60()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_61 = local_t2p_l356_bd67c8ae33_19.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l355_f589554cb5_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l352_a99d0414e6_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l353_e7ab0aad91_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l354_3cc7795cc5_2.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture2.get()
                        value_80 = _Cell(value_79)
                        return value_73(value_76, value_78, value_80)
                    return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800), (state, capture0, capture1, capture2,))
                value_81 = _roots.keep(value_73(value_68, value_70, value_72))
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_66, value_82)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a0cbc67f2 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0a0cbc67f2(state, local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1, local_t2p_l391_0a6d4143c5_2, local_t2p_l392_0156687b58_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0a0cbc67f2"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a0cbc67f2, unit_5e7fb6711d90, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a0cbc67f2:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a0cbc67f2 = True
    with state._heap.frame(state, (local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1, local_t2p_l391_0a6d4143c5_2, local_t2p_l392_0156687b58_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l392_0156687b58_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l392_0156687b58_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:4165:4197:arrayPattern")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l392_0156687b58_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l389_3da7494dc8_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l390_a7b6cdc305_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l391_0a6d4143c5_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__8b18bd8c92(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_24(value_27, value_29, value_31)
                    return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__8b18bd8c92, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__8b18bd8c92), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_24(value_19, value_21, value_23))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc2d2c1135 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__cc2d2c1135(state, local_t2p_l525_a3d70e171d_0, local_t2p_l526_573d1a5220_1, local_t2p_l527_e0c5459c24_2, local_t2p_l528_c499f3437c_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__cc2d2c1135"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc2d2c1135, unit_1ff4e8910549, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc2d2c1135:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc2d2c1135 = True
    with state._heap.frame(state, (local_t2p_l525_a3d70e171d_0, local_t2p_l526_573d1a5220_1, local_t2p_l527_e0c5459c24_2, local_t2p_l528_c499f3437c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l528_c499f3437c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l528_c499f3437c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("impl_3311")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("ctx")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("fiber")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l528_c499f3437c_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l525_a3d70e171d_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l526_573d1a5220_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l527_e0c5459c24_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _Cell(value_33)
                        return value_27(value_30, value_32, value_34)
                    return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0), (state, capture0, capture1, capture2,))
                value_35 = _roots.keep(value_27(value_22, value_24, value_26))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e60fa4fb6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1e60fa4fb6(state, local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1, local_t2p_l531_fc838e851f_2, local_t2p_l532_691e756ac2_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1e60fa4fb6"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e60fa4fb6, unit_0855831083a6, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e60fa4fb6:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e60fa4fb6 = True
    with state._heap.frame(state, (local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1, local_t2p_l531_fc838e851f_2, local_t2p_l532_691e756ac2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l532_691e756ac2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l529_e1ecbfe862_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l530_ba9203539e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l531_fc838e851f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__a0cd2ac865(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__a0cd2ac865, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__a0cd2ac865), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_6, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__703b9660da = False
def fn_vendor_loader_src_config_isolate_ts_t2p__703b9660da(state, local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__703b9660da"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__703b9660da, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__703b9660da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__703b9660da = True
    with state._heap.frame(state, (local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l548_ea772ff224_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l548_ea772ff224_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("symbol_3255")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l549_ee579b0f4e_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l549_ee579b0f4e_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l549_ee579b0f4e_10
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                    if value_14:
                        value_16 = local_t2p_l548_ea772ff224_3.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("entry_2600")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("ctx")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("reflect")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("store")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l548_ea772ff224_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("symbol_3255")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_29, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_15 = value_35
                    else:
                        value_36 = local_t2p_l549_ee579b0f4e_10
                        value_15 = value_36
                    value_37 = _roots.keep(value_15)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l548_ea772ff224_3.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l545_923cc8f8e1_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l546_a6850d7b55_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l547_9596fa1b52_2.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__0e943cd7bc(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        return value_48(value_51, value_53, value_55)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__0e943cd7bc, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__0e943cd7bc), (state, capture0, capture1, capture2,))
                value_56 = _roots.keep(value_48(value_43, value_45, value_47))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_57)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae = False
def fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae(state, local_t2p_l608_0813a5c274_0, local_t2p_l609_8eb6f84026_1, local_t2p_l610_8fcb7e5587_2, local_t2p_l611_023b6f0a0f_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_b9779561961f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae = True
    with state._heap.frame(state, (local_t2p_l608_0813a5c274_0, local_t2p_l609_8eb6f84026_1, local_t2p_l610_8fcb7e5587_2, local_t2p_l611_023b6f0a0f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l611_023b6f0a0f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l611_023b6f0a0f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("newMap_2668")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l611_023b6f0a0f_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("name_3036")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_11, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l611_023b6f0a0f_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("oldMap_2985")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l611_023b6f0a0f_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("name_3036")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_25, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_20, value_34)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l611_023b6f0a0f_3.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l608_0813a5c274_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l609_8eb6f84026_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l610_8fcb7e5587_2.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__ded25f7b50(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        return value_48(value_51, value_53, value_55)
                    return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__ded25f7b50, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__ded25f7b50), (state, capture0, capture1, capture2,))
                value_56 = _roots.keep(value_48(value_43, value_45, value_47))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_57)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ddf3e7e80 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8ddf3e7e80(state, local_t2p_l612_762577214f_0, local_t2p_l613_d8b1291d46_1, local_t2p_l614_a15f3c9119_2, local_t2p_l615_35d3ad9da5_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8ddf3e7e80"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ddf3e7e80, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ddf3e7e80:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ddf3e7e80 = True
    with state._heap.frame(state, (local_t2p_l612_762577214f_0, local_t2p_l613_d8b1291d46_1, local_t2p_l614_a15f3c9119_2, local_t2p_l615_35d3ad9da5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l615_35d3ad9da5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("delim_3134")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("delim")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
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
                value_11 = local_t2p_l615_35d3ad9da5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l612_762577214f_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l613_d8b1291d46_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l614_a15f3c9119_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__93e49235ae), (state, capture0, capture1, capture2,))
                value_27 = _roots.keep(value_19(value_14, value_16, value_18))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3(state, local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3 = True
    with state._heap.frame(state, (local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l627_ec02110cf1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("name_3036")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("name")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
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
                value_11 = local_t2p_l627_ec02110cf1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l624_a8286437f2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l625_0c37b66775_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l626_61cc1c48af_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__380ccebbbe(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__380ccebbbe, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__380ccebbbe), (state, capture0, capture1, capture2,))
                value_27 = _roots.keep(value_19(value_14, value_16, value_18))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5baf372e1 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f5baf372e1(state, local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f5baf372e1"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5baf372e1, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5baf372e1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5baf372e1 = True
    with state._heap.frame(state, (local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l706_09657225a7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("name_2755")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("name")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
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
                value_11 = local_t2p_l706_09657225a7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l703_80f3c30de0_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l704_98633b8250_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l705_e7f5534963_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348), (state, capture0, capture1, capture2,))
                value_27 = _roots.keep(value_19(value_14, value_16, value_18))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__2df7648965 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__2df7648965(state, local_t2p_l723_b1605f31d7_0, local_t2p_l724_f6c3da6884_1, local_t2p_l725_4c74794d5e_2, local_t2p_l726_e7c44aaf9c_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__2df7648965"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2df7648965, unit_22d61b347086, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2df7648965:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2df7648965 = True
    with state._heap.frame(state, (local_t2p_l723_b1605f31d7_0, local_t2p_l724_f6c3da6884_1, local_t2p_l725_4c74794d5e_2, local_t2p_l726_e7c44aaf9c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l726_e7c44aaf9c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("next_2607")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l726_e7c44aaf9c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l726_e7c44aaf9c_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l723_b1605f31d7_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l724_f6c3da6884_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l725_4c74794d5e_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__1854c3757e(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__1854c3757e, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__1854c3757e), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
