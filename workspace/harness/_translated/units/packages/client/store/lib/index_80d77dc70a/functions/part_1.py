# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d = False
def fn_packages_client_store_lib_index_js_notif_6baa841d6d(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5):
    "Generated function: fn_packages_client_store_lib_index_js_notif_6baa841d6d"
    global _linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l7_cf2c831fd4_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = _roots.keep(local_t2p_l7_cf2c831fd4_7)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = local_t2p_l4_683efe3e44_3.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_10, value_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l7_cf2c831fd4_7)
                            value_15 = value_14
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l8_73d7c64049_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8_73d7c64049_19.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(0.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_22, value_23)
                        local_t2p_l9_48b1474cb7_24 = value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_28 = local_t2p_l9_48b1474cb7_24
                                            value_29 = value_28 >= 0.0
                                            value_30 = value_29
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_30:
                                            break
                                        try:
                                            def value_31():
                                                nonlocal local_t2p_l9_48b1474cb7_24
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l8_73d7c64049_19.get()
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = local_t2p_l9_48b1474cb7_24
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_33, value_35)
                                                        _stmt_stack[-1].append(value_36)
                                                        local_t2p_l10_bfb1783f2d_36 = value_36
                                                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_36)
                                                    with _roots.heap.statement_context:
                                                        value_38 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_40 = local_t2p_l10_bfb1783f2d_36
                                                                    value_41 = _Cell(value_40)
                                                                    _stmt_stack[-1].append(value_41)
                                                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_42)
                                                                    value_43 = _Cell(value_42)
                                                                    _stmt_stack[-1].append(value_43)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_44 = _Vector([], 0)
                                                                            local_t2p_l11_3de17e38ad_44 = _roots.bind(_Cell(value_44))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_46 = _roots.keep(local_t2p_l11_3de17e38ad_44)
                                                                            value_47 = _Cell(value_46)
                                                                            _stmt_stack[-1].append(value_47)
                                                                            value_48 = local_t2p_l6_67104717c4_5.get()
                                                                            _stmt_stack[-1].append(value_48)
                                                                            value_49 = _Cell(value_48)
                                                                            _stmt_stack[-1].append(value_49)
                                                                            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_47, value_49)
                                                                        value_51 = _roots.keep(local_t2p_l11_3de17e38ad_44)
                                                                        value_52 = value_51
                                                                    value_53 = _Cell(value_52)
                                                                    _stmt_stack[-1].append(value_53)
                                                                    value_54 = _Cell("listener")
                                                                    _stmt_stack[-1].append(value_54)
                                                                    value_55 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_55)
                                                                    value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_41, value_43, value_53, value_54, value_55)
                                                                    _stmt_stack[-1].append(value_56)
                                                            except _Thrown as value_39:
                                                                if value_39.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l12_ce5cecb714_56 = _roots.bind(_Cell(value_39.value))
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_58 = _Cell("console")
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
                                                                                    value_64 = "error"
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
                                                                                    with _roots.heap.statement_context:
                                                                                        value_81 = ""
                                                                                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                                                                                        _stmt_stack[-1].append(value_82)
                                                                                        value_83 = _Cell(value_82)
                                                                                        _stmt_stack[-1].append(value_83)
                                                                                        value_84 = local_t2p_l5_b0cb50bf84_4.get()
                                                                                        _stmt_stack[-1].append(value_84)
                                                                                        value_85 = _Cell(value_84)
                                                                                        _stmt_stack[-1].append(value_85)
                                                                                        value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_85)
                                                                                        _stmt_stack[-1].append(value_86)
                                                                                        value_87 = _Cell(value_86)
                                                                                        _stmt_stack[-1].append(value_87)
                                                                                        value_88 = " subscriber failed:"
                                                                                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                                                                        _stmt_stack[-1].append(value_89)
                                                                                        value_90 = _Cell(value_89)
                                                                                        _stmt_stack[-1].append(value_90)
                                                                                        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_87, value_90)
                                                                                        _stmt_stack[-1].append(value_91)
                                                                                        value_92 = _Cell(value_91)
                                                                                        _stmt_stack[-1].append(value_92)
                                                                                        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_83, value_92)
                                                                                        _stmt_stack[-1].append(value_93)
                                                                                        value_94 = _Cell(value_93)
                                                                                        _stmt_stack[-1].append(value_94)
                                                                                        value_95 = local_t2p_l12_ce5cecb714_56.get()
                                                                                        _stmt_stack[-1].append(value_95)
                                                                                        value_96 = _Cell(value_95)
                                                                                        _stmt_stack[-1].append(value_96)
                                                                                        value_97 = _roots.keep(_Vector([value_94, value_96], 2))
                                                                                        local_t2p_l16_0ee134e0ea_97 = _roots.bind(_Cell(value_97))
                                                                                    value_99 = _roots.keep(local_t2p_l16_0ee134e0ea_97)
                                                                                    value_100 = value_99
                                                                                value_101 = _Cell(value_100)
                                                                                _stmt_stack[-1].append(value_101)
                                                                                value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_101)
                                                                                _stmt_stack[-1].append(value_102)
                                                                                value_103 = value_102
                                                                else:
                                                                    raise
                                                        except BaseException as value_39:
                                                            value_38 = value_39
                                                        if not isinstance(value_38, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_38):
                                                                    pass
                                                            except BaseException as value_39:
                                                                value_38 = value_39
                                                        if value_38 is not None:
                                                            raise value_38
                                            value_31()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_104():
                                                nonlocal local_t2p_l9_48b1474cb7_24
                                                _stmt_stack.append([])
                                                try:
                                                    value_105 = local_t2p_l8_73d7c64049_19.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _Cell(value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = local_t2p_l9_48b1474cb7_24
                                                    value_108 = value_107 + 1.0
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_106, value_109)
                                                    local_t2p_l9_48b1474cb7_24 = value_110
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_104()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_27:
                                if value_27.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l17_abcbcd630c_110 = _roots.bind(_Cell(value_27.value))
                                        with _roots.heap.statement_context:
                                            value_112 = None
                                            try:
                                                try:
                                                    def value_114():
                                                        nonlocal local_t2p_l9_48b1474cb7_24
                                                        with _roots.heap.statement_context:
                                                            value_115 = local_t2p_l8_73d7c64049_19.get()
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_116)
                                                    value_114()
                                                except _Thrown as value_113:
                                                    if value_113.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l18_8601e4b9fd_117 = _roots.bind(_Cell(value_113.value))
                                                    else:
                                                        raise
                                            except BaseException as value_113:
                                                value_112 = value_113
                                            if not isinstance(value_112, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_112):
                                                        pass
                                                except BaseException as value_113:
                                                    value_112 = value_113
                                            if value_112 is not None:
                                                raise value_112
                                        _stmt_stack.append([])
                                        try:
                                            value_119 = local_t2p_l17_abcbcd630c_110.get()
                                            _stmt_stack[-1].append(value_119)
                                            raise _Thrown("_exception_e18b50ad06c684", value_119, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_27:
                            value_26 = value_27
                        if not isinstance(value_26, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_26):
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l8_73d7c64049_19.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_121)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_27:
                                value_26 = value_27
                        if value_26 is not None:
                            raise value_26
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

_linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8 = False
def fn_packages_client_store_lib_index_js_rafBa_f994ec54b8(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3):
    "Generated function: fn_packages_client_store_lib_index_js_rafBa_f994ec54b8"
    global _linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8, unit_232313f05355, unit_49228ae20139, unit_4d89f1d7a209, unit_5f3e1c5488dd, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_a as unit_5f3e1c5488dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8 = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("schedule")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l104_7e36effbcb_7 = value_7
                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("scheduled")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l105_94afa48e74_11 = value_11
                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l104_7e36effbcb_7
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("requestAnimationFrame")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_15, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = "function"
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_20, value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_27)
                if value_28:
                    value_30 = _Cell("")
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(1.0)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell("(fn) => {\n\t\trequestAnimationFrame(() => {\n\t\t\tfn();\n\t\t});\n\t}")
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(True)
                    _stmt_stack[-1].append(value_34)
                    def value_35():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_35()
                        return _Function(unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f, invoke, clone, state._function_code(unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f), (state, ))
                    value_36 = _roots.keep(value_35())
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_30, value_31, value_32, value_33, value_34, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_29 = value_38
                else:
                    value_39 = _Cell("")
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(1.0)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell("(fn) => {\n\t\tqueueMicrotask(fn);\n\t}")
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(False)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(True)
                    _stmt_stack[-1].append(value_43)
                    def value_44():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_1cc0825600(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_44()
                        return _Function(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_1cc0825600, invoke, clone, state._function_code(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_1cc0825600), (state, ))
                    value_45 = _roots.keep(value_44())
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_39, value_40, value_41, value_42, value_43, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_29 = value_47
                value_48 = _Cell(value_29)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l105_94afa48e74_11
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = False
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = _Cell("")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(0.0)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("() => {\n\t\tif (scheduled) return;\n\t\tscheduled = true;\n\t\tschedule(() => {\n\t\t\tscheduled = false;\n\t\t\tnotify();\n\t\t});\n\t}")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l103_c6600a5705_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l104_7e36effbcb_7
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l105_94afa48e74_11
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture1.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture2.get()
                        value_74 = _Cell(value_73)
                        return value_67(value_70, value_72, value_74)
                    return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326), (state, capture0, capture1, capture2,))
                value_75 = _roots.keep(value_67(value_62, value_64, value_66))
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_56, value_57, value_58, value_59, value_60, value_76)
                _stmt_stack[-1].append(value_77)
                _roots.operands[0].append(value_77)
                return value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15 = False
def fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15(state, local_t2p_l218_d0778f7314_0, local_t2p_l219_02df5149c4_1, local_t2p_l220_e44eb8cb0e_2, local_t2p_l221_d6c300ab65_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15, unit_232313f05355, unit_4d89f1d7a209, unit_8503b917afb1, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15 = True
    with state._heap.frame(state, (local_t2p_l218_d0778f7314_0, local_t2p_l219_02df5149c4_1, local_t2p_l220_e44eb8cb0e_2, local_t2p_l221_d6c300ab65_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("requestAnimationFrame")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(0.0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("() => {\n\t\t\tfn();\n\t\t}")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l221_d6c300ab65_3.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                return value_18(value_21)
                            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc), (state, capture0,))
                        value_22 = _roots.keep(value_18(value_17))
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_11, value_12, value_13, value_14, value_15, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _roots.keep(_Vector([value_25], 1))
                        local_t2p_l222_6f0d581dde_26 = _roots.bind(_Cell(value_26))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l222_6f0d581dde_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("requestAnimationFrame")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_8, value_10, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f = False
def fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f(state, local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f, unit_0512a5b21d7f
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f = True
    with state._heap.frame(state, (local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l562_5ff29ab6b7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l559_2c535902bc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l560_5d6fc149fa_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344(state, value_6, value_8, value_10)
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

_linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a = False
def fn_packages_client_store_lib_index_js__init_e4f05cdf4a(state) -> None:
    "Generated function: fn_packages_client_store_lib_index_js__init_e4f05cdf4a"
    global _linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a, unit_150b0a3505e0, unit_5effed955642, unit_5f1acd6a945c, unit_8503b917afb1, unit_fa6768f26563, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_e as unit_5effed955642
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_d0870411f5(state)
                    def clone():
                        return value_3()
                    return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_d0870411f5, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_d0870411f5), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04(state)
                    def clone():
                        return value_6()
                    return _Function(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04, invoke, clone, state._function_code(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04), (state, ))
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
                value_10 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21(state)
                    def clone():
                        return value_12()
                    return _Function(unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21, invoke, clone, state._function_code(unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed(state)
                    def clone():
                        return value_15()
                    return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f = False
def fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f = True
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
