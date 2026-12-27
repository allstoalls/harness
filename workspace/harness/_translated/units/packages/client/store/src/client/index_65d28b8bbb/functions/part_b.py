# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_src_client_index_t_3769eb0b3e = False
def fn_packages_client_store_src_client_index_t_3769eb0b3e(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5):
    "Generated function: fn_packages_client_store_src_client_index_t_3769eb0b3e"
    global _linked_fn_packages_client_store_src_client_index_t_3769eb0b3e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_src_client_index_t_3769eb0b3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_src_client_index_t_3769eb0b3e = True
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
                                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_279636____a329d99edb(state, value_10, value_12)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273711____a2a8ae1ecc(state, value_18)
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
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_277025____98695c872f(state, value_22, value_23)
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
                                                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfAt_278552____bbd79b15ab(state, value_33, value_35)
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
                                                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
                                                                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_279636____a329d99edb(state, value_47, value_49)
                                                                        value_51 = _roots.keep(local_t2p_l11_3de17e38ad_44)
                                                                        value_52 = value_51
                                                                    value_53 = _Cell(value_52)
                                                                    _stmt_stack[-1].append(value_53)
                                                                    value_54 = _Cell("listener")
                                                                    _stmt_stack[-1].append(value_54)
                                                                    value_55 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_55)
                                                                    value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_53, value_54, value_55)
                                                                    _stmt_stack[-1].append(value_56)
                                                            except _Thrown as value_39:
                                                                if value_39.type_key == "_exception_1aae260824799b":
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
                                                                                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_64,))
                                                                                    _stmt_stack[-1].append(value_65)
                                                                                    value_66 = _Cell(value_65)
                                                                                    _stmt_stack[-1].append(value_66)
                                                                                    value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1223_d42a7feef2(state, value_63, value_66)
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
                                                                                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_70, value_72)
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
                                                                                        value_81 = local_t2p_l5_b0cb50bf84_4.get()
                                                                                        _stmt_stack[-1].append(value_81)
                                                                                        value_82 = _Cell(value_81)
                                                                                        _stmt_stack[-1].append(value_82)
                                                                                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsToString_132660____30382b5edb(state, value_82)
                                                                                        value_84 = value_83 + " subscriber failed:"
                                                                                        value_85 = "" + value_84
                                                                                        value_86 = value_85
                                                                                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_86,))
                                                                                        _stmt_stack[-1].append(value_87)
                                                                                        value_88 = _Cell(value_87)
                                                                                        _stmt_stack[-1].append(value_88)
                                                                                        value_89 = local_t2p_l12_ce5cecb714_56.get()
                                                                                        _stmt_stack[-1].append(value_89)
                                                                                        value_90 = _Cell(value_89)
                                                                                        _stmt_stack[-1].append(value_90)
                                                                                        value_91 = _roots.keep(_Vector([value_88, value_90], 2))
                                                                                        local_t2p_l16_0ee134e0ea_91 = _roots.bind(_Cell(value_91))
                                                                                    value_93 = _roots.keep(local_t2p_l16_0ee134e0ea_91)
                                                                                    value_94 = value_93
                                                                                value_95 = _Cell(value_94)
                                                                                _stmt_stack[-1].append(value_95)
                                                                                value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsCallPropertyMember_1263_ff835f8495(state, value_76, value_78, value_80, value_95)
                                                                                _stmt_stack[-1].append(value_96)
                                                                                value_97 = value_96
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
                                            def value_98():
                                                nonlocal local_t2p_l9_48b1474cb7_24
                                                _stmt_stack.append([])
                                                try:
                                                    value_99 = local_t2p_l8_73d7c64049_19.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = local_t2p_l9_48b1474cb7_24
                                                    value_102 = value_101 + 1.0
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_277025____98695c872f(state, value_100, value_103)
                                                    local_t2p_l9_48b1474cb7_24 = value_104
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_98()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_27:
                                if value_27.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l17_abcbcd630c_104 = _roots.bind(_Cell(value_27.value))
                                        with _roots.heap.statement_context:
                                            value_106 = None
                                            try:
                                                try:
                                                    def value_108():
                                                        nonlocal local_t2p_l9_48b1474cb7_24
                                                        with _roots.heap.statement_context:
                                                            value_109 = local_t2p_l8_73d7c64049_19.get()
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = _Cell(value_109)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_276173____4b3b8c8221(state, value_110)
                                                    value_108()
                                                except _Thrown as value_107:
                                                    if value_107.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l18_8601e4b9fd_111 = _roots.bind(_Cell(value_107.value))
                                                    else:
                                                        raise
                                            except BaseException as value_107:
                                                value_106 = value_107
                                            if not isinstance(value_106, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_106):
                                                        pass
                                                except BaseException as value_107:
                                                    value_106 = value_107
                                            if value_106 is not None:
                                                raise value_106
                                        _stmt_stack.append([])
                                        try:
                                            value_113 = local_t2p_l17_abcbcd630c_104.get()
                                            _stmt_stack[-1].append(value_113)
                                            raise _Thrown("_exception_1aae260824799b", value_113, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                        value_114 = local_t2p_l8_73d7c64049_19.get()
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell(value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_276173____4b3b8c8221(state, value_115)
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_117)
                raise _Return(value_117)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_src_client_index_t_b1d2632615 = False
def fn_packages_client_store_src_client_index_t_b1d2632615(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4):
    "Generated function: fn_packages_client_store_src_client_index_t_b1d2632615"
    global _linked_fn_packages_client_store_src_client_index_t_b1d2632615, unit_0a05ea1d6cc5, unit_11a149723aa0, unit_21f844117e8f, unit_27960cb8dfcf, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f0eb3359aab, unit_5f0f0cb32e4c, unit_5f1acd6a945c, unit_717b37148409, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a2e5f9424655, unit_ac73ed8aef22, unit_b10c8f6c7b26, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_ed9069bbfe87, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_store_src_client_index_t_b1d2632615:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_f as unit_0a05ea1d6cc5
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from pcc_npm_zustand.units.esm import vanilla_96b7397ded as unit_21f844117e8f
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_6 as unit_27960cb8dfcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_4 as unit_5f0eb3359aab
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_1 as unit_5f0f0cb32e4c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zustand.units.esm import middleware_2df27b4346 as unit_717b37148409
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_e as unit_a2e5f9424655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_d as unit_b10c8f6c7b26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_a as unit_ed9069bbfe87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_src_client_index_t_b1d2632615 = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("withSelector")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l111_90fcc95819_8 = value_8
                _roots.scopes[-1].append(local_t2p_l111_90fcc95819_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("api")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l112_d2555c70f0_12 = value_12
                _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("subscribe")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l113_2af19f2002_16 = value_16
                _roots.scopes[-1].append(local_t2p_l113_2af19f2002_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l111_90fcc95819_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_______npm_catalog_evidence_20261017_cach_8cd019a545.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("subscribeWithSelector")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("subscribeWithSelector")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_21, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = _Cell("")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(0.0)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l109_9cb708f1bd_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        def value_35(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_27960cb8dfcf.fn_packages_client_store_src_client_index_t_f281119ac4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_36 = capture0.get()
                                value_37 = _storage._copy_1aae260824799b(value_36, True)
                                value_38 = _Cell(value_37)
                                return value_35(value_38)
                            return _Function(unit_27960cb8dfcf.fn_packages_client_store_src_client_index_t_f281119ac4, invoke, clone, state._function_code(unit_27960cb8dfcf.fn_packages_client_store_src_client_index_t_f281119ac4), (state, capture0,))
                        value_39 = _roots.keep(value_35(value_34))
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_28, value_29, value_30, value_31, value_32, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _roots.keep(_Vector([value_42], 1))
                        local_t2p_l114_c1b047f1d0_43 = _roots.bind(_Cell(value_43))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l114_c1b047f1d0_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("subscribeWithSelector")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_25, value_27, value_47, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l112_d2555c70f0_12
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = state.global_______npm_catalog_evidence_20261017_cach_e555a3e404.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("createStore")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("createStore")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_56, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                with _roots.heap.scope_context:
                    try:
                        value_63 = _Vector([], 0)
                        local_t2p_l115_7d3eede67d_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l115_7d3eede67d_63)
                    value_66 = value_65
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("createStore")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_60, value_62, value_67, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l111_90fcc95819_8
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _roots.keep(_Vector([value_77], 1))
                        local_t2p_l116_1b5eaeac14_78 = _roots.bind(_Cell(value_78))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l116_1b5eaeac14_78)
                    value_81 = value_80
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("createStore(...)")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_71, value_73, value_82, value_83, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_88 = local_t2p_l110_ea352cdc7a_4.get()
                        local_t2p_l117_eddef7ff3e_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_88)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l117_eddef7ff3e_88
                    value_91 = value_90.tag
                    value_92 = value_91 == 0
                    value_93 = value_92
                    if not value_92:
                        value_94 = local_t2p_l117_eddef7ff3e_88
                        value_95 = value_94.tag
                        value_96 = value_95 == 1
                        value_93 = value_96
                    if value_93:
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_98)
                        value_97 = value_98
                    else:
                        value_99 = local_t2p_l117_eddef7ff3e_88
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("persist")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_97 = value_102
                    value_103 = _roots.keep(value_97)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsTruthy_130006____41f08c9c03(state, value_104)
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = _Cell("packages_client_store_src_client_index_ts:6921")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("attachPersistence")
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(2.0)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(True)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(True)
                        _stmt_stack[-1].append(value_111)
                        def value_112():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ed9069bbfe87.fn_packages_client_store_src_client_index_t_2f733894cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_112()
                            return _Function(unit_ed9069bbfe87.fn_packages_client_store_src_client_index_t_2f733894cc, invoke, clone, state._function_code(unit_ed9069bbfe87.fn_packages_client_store_src_client_index_t_2f733894cc), (state, ))
                        value_113 = _roots.keep(value_112())
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_106, value_107, value_108, value_109, value_110, value_111, value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_119 = local_t2p_l112_d2555c70f0_12
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l110_ea352cdc7a_4.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell("persist")
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_124, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell("name")
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_127, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _roots.keep(_Vector([value_122, value_130], 2))
                                local_t2p_l118_0f6ac37989_131 = _roots.bind(_Cell(value_131))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l118_0f6ac37989_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("attachPersistence")
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(True)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_116, value_118, value_135, value_136, value_137)
                        _stmt_stack[-1].append(value_138)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_139 = local_t2p_l113_2af19f2002_16
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("subscribe")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(1.0)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(False)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(True)
                _stmt_stack[-1].append(value_145)
                value_146 = local_t2p_l112_d2555c70f0_12
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                def value_148(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_5f0f0cb32e4c.fn_packages_client_store_src_client_index_t_373aa4d24d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_149 = capture0.get()
                        value_150 = _Cell(value_149)
                        return value_148(value_150)
                    return _Function(unit_5f0f0cb32e4c.fn_packages_client_store_src_client_index_t_373aa4d24d, invoke, clone, state._function_code(unit_5f0f0cb32e4c.fn_packages_client_store_src_client_index_t_373aa4d24d), (state, capture0,))
                value_151 = _roots.keep(value_148(value_147))
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_141, value_142, value_143, value_144, value_145, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_140, value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_156 = local_t2p_l110_ea352cdc7a_4.get()
                        local_t2p_l119_ee62bc8e3f_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_156)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_158 = local_t2p_l119_ee62bc8e3f_156
                    value_159 = value_158.tag
                    value_160 = value_159 == 0
                    value_161 = value_160
                    if not value_160:
                        value_162 = local_t2p_l119_ee62bc8e3f_156
                        value_163 = value_162.tag
                        value_164 = value_163 == 1
                        value_161 = value_164
                    if value_161:
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_166)
                        value_165 = value_166
                    else:
                        value_167 = local_t2p_l119_ee62bc8e3f_156
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("flush")
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_168, value_169)
                        _stmt_stack[-1].append(value_170)
                        value_165 = value_170
                    value_171 = _roots.keep(value_165)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = "raf"
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_173,))
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsStrictEqual_113284____28d7d3f397(state, value_172, value_175)
                value_177 = value_176
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_177,))
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_73e301235121.fn_t2p_rt_core_ts_jsTruthy_130006____41f08c9c03(state, value_179)
                if value_180:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_181 = _Cell("listeners")
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_181, value_182)
                            _stmt_stack[-1].append(value_183)
                            local_t2p_l120_83e9545801_183 = value_183
                            _roots.scopes[-1].append(local_t2p_l120_83e9545801_183)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_185 = _Cell("flush")
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(False)
                            _stmt_stack[-1].append(value_186)
                            value_187 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_185, value_186)
                            _stmt_stack[-1].append(value_187)
                            local_t2p_l121_e79894b9e9_187 = value_187
                            _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_187)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_189 = local_t2p_l120_83e9545801_183
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell("Set")
                            _stmt_stack[-1].append(value_191)
                            value_192 = _Cell(True)
                            _stmt_stack[-1].append(value_192)
                            value_193 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_191, value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            with _roots.heap.scope_context:
                                try:
                                    value_195 = _Vector([], 0)
                                    local_t2p_l122_6062ad4e09_195 = _roots.bind(_Cell(value_195))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_197 = _roots.keep(local_t2p_l122_6062ad4e09_195)
                                value_198 = value_197
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_194, value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_190, value_201)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_203 = local_t2p_l121_e79894b9e9_187
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = _Cell("packages_client_store_src_client_index_ts:4028")
                            _stmt_stack[-1].append(value_205)
                            value_206 = _Cell("rafBatch")
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(1.0)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell("")
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(True)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(True)
                            _stmt_stack[-1].append(value_210)
                            def value_211():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_11a149723aa0.fn_packages_client_store_src_client_index_t_5f441c93dd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_211()
                                return _Function(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_5f441c93dd, invoke, clone, state._function_code(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_5f441c93dd), (state, ))
                            value_212 = _roots.keep(value_211())
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_205, value_206, value_207, value_208, value_209, value_210, value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_218 = _Cell("")
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell("")
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(False)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _Cell(True)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = local_t2p_l120_83e9545801_183
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    def value_225(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_0a05ea1d6cc5.fn_packages_client_store_src_client_index_t_3777e6e942(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_226 = capture0.get()
                                            value_227 = _Cell(value_226)
                                            return value_225(value_227)
                                        return _Function(unit_0a05ea1d6cc5.fn_packages_client_store_src_client_index_t_3777e6e942, invoke, clone, state._function_code(unit_0a05ea1d6cc5.fn_packages_client_store_src_client_index_t_3777e6e942), (state, capture0,))
                                    value_228 = _roots.keep(value_225(value_224))
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_218, value_219, value_220, value_221, value_222, value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _roots.keep(_Vector([value_231], 1))
                                    local_t2p_l123_b768544202_232 = _roots.bind(_Cell(value_232))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_234 = _roots.keep(local_t2p_l123_b768544202_232)
                                value_235 = value_234
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell("rafBatch")
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(True)
                            _stmt_stack[-1].append(value_238)
                            value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_215, value_217, value_236, value_237, value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_204, value_240)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_242 = local_t2p_l112_d2555c70f0_12
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                                    _stmt_stack[-1].append(value_244)
                                    local_t2p_l124_90f030d837_244 = value_244
                                    _roots.scopes[-1].append(local_t2p_l124_90f030d837_244)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_246 = local_t2p_l124_90f030d837_244
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = "subscribe"
                                    value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_248,))
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1223_d42a7feef2(state, value_247, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    local_t2p_l125_dfc203f750_251 = value_251
                                    _roots.scopes[-1].append(local_t2p_l125_dfc203f750_251)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_253 = local_t2p_l124_90f030d837_244
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = local_t2p_l125_dfc203f750_251
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_254, value_256)
                                    _stmt_stack[-1].append(value_257)
                                    local_t2p_l126_a538c967b7_257 = value_257
                                    _roots.scopes[-1].append(local_t2p_l126_a538c967b7_257)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_259 = local_t2p_l126_a538c967b7_257
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = local_t2p_l124_90f030d837_244
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = local_t2p_l125_dfc203f750_251
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_265 = local_t2p_l121_e79894b9e9_187
                                        value_266 = _Cell(value_265)
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266)
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = _Cell(value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = _roots.keep(_Vector([value_268], 1))
                                        local_t2p_l127_ca7e0756c7_269 = _roots.bind(_Cell(value_269))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_271 = _roots.keep(local_t2p_l127_ca7e0756c7_269)
                                    value_272 = value_271
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsCallPropertyMember_1263_ff835f8495(state, value_260, value_262, value_264, value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = value_274
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    _stmt_stack.append([])
                                    try:
                                        value_276 = _Cell("subscribe")
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell("")
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = _Cell(False)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _Cell(True)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = local_t2p_l120_83e9545801_183
                                        value_282 = _Cell(value_281)
                                        _stmt_stack[-1].append(value_282)
                                        def value_283(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_766533c849(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_284 = capture0.get()
                                                value_285 = _Cell(value_284)
                                                return value_283(value_285)
                                            return _Function(unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_766533c849, invoke, clone, state._function_code(unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_766533c849), (state, capture0,))
                                        value_286 = _roots.keep(value_283(value_282))
                                        value_287 = _Cell(value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_276, value_277, value_278, value_279, value_280, value_287)
                                        _stmt_stack[-1].append(value_288)
                                        local_t2p_l128_3a025aedb1_288 = value_288
                                        _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_288)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_290 = local_t2p_l113_2af19f2002_16
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = local_t2p_l128_3a025aedb1_288
                                        value_293 = _Cell(value_292)
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_291, value_293)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_295 = local_t2p_l128_3a025aedb1_288
                                    value_296 = value_295
                                value_297 = _roots.keep(value_296)
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_298 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_298)
                        local_t2p_l129_56603719a4_298 = value_298
                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_298)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_300 = local_t2p_l129_56603719a4_298
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell(0.0)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell("")
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(False)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(True)
                        _stmt_stack[-1].append(value_307)
                        value_308 = local_t2p_l112_d2555c70f0_12
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        def value_310(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_b10c8f6c7b26.fn_packages_client_store_src_client_index_t_0dbef2ae65(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_311 = capture0.get()
                                value_312 = _Cell(value_311)
                                return value_310(value_312)
                            return _Function(unit_b10c8f6c7b26.fn_packages_client_store_src_client_index_t_0dbef2ae65, invoke, clone, state._function_code(unit_b10c8f6c7b26.fn_packages_client_store_src_client_index_t_0dbef2ae65), (state, capture0,))
                        value_313 = _roots.keep(value_310(value_309))
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_303, value_304, value_305, value_306, value_307, value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_301, value_302, value_316)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_318 = local_t2p_l129_56603719a4_298
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(1.0)
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell("")
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(False)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(True)
                        _stmt_stack[-1].append(value_325)
                        value_326 = local_t2p_l113_2af19f2002_16
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        def value_328(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_5f0eb3359aab.fn_packages_client_store_src_client_index_t_e0e6154e16(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_329 = capture0.get()
                                value_330 = _Cell(value_329)
                                return value_328(value_330)
                            return _Function(unit_5f0eb3359aab.fn_packages_client_store_src_client_index_t_e0e6154e16, invoke, clone, state._function_code(unit_5f0eb3359aab.fn_packages_client_store_src_client_index_t_e0e6154e16), (state, capture0,))
                        value_331 = _roots.keep(value_328(value_327))
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_321, value_322, value_323, value_324, value_325, value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_319, value_320, value_334)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_336 = local_t2p_l129_56603719a4_298
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell("update")
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell("update")
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(1.0)
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell("")
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(False)
                        _stmt_stack[-1].append(value_342)
                        value_343 = _Cell(True)
                        _stmt_stack[-1].append(value_343)
                        value_344 = local_t2p_l112_d2555c70f0_12
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        def value_346(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_ed9069bbfe87.fn_packages_client_store_src_client_index_t_2e103f635c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_347 = capture0.get()
                                value_348 = _Cell(value_347)
                                return value_346(value_348)
                            return _Function(unit_ed9069bbfe87.fn_packages_client_store_src_client_index_t_2e103f635c, invoke, clone, state._function_code(unit_ed9069bbfe87.fn_packages_client_store_src_client_index_t_2e103f635c), (state, capture0,))
                        value_349 = _roots.keep(value_346(value_345))
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_339, value_340, value_341, value_342, value_343, value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_337, value_338, value_352)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_354 = local_t2p_l129_56603719a4_298
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell("set")
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell("set")
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell(1.0)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell("")
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(False)
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell(True)
                        _stmt_stack[-1].append(value_361)
                        value_362 = local_t2p_l112_d2555c70f0_12
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        def value_364(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_27960cb8dfcf.fn_packages_client_store_src_client_index_t_636bb6c092(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_365 = capture0.get()
                                value_366 = _Cell(value_365)
                                return value_364(value_366)
                            return _Function(unit_27960cb8dfcf.fn_packages_client_store_src_client_index_t_636bb6c092, invoke, clone, state._function_code(unit_27960cb8dfcf.fn_packages_client_store_src_client_index_t_636bb6c092), (state, capture0,))
                        value_367 = _roots.keep(value_364(value_363))
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_357, value_358, value_359, value_360, value_361, value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_355, value_356, value_370)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_372 = local_t2p_l129_56603719a4_298
                    value_373 = value_372
                _roots.operands[0].append(value_373)
                return value_373
            except (_Return, _Thrown) as _stmt_error:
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
                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_374)
                return value_374
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_src_client_index_t_cbac214de9 = False
def fn_packages_client_store_src_client_index_t_cbac214de9(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, local_t2p_l259_a965fa378c_2, local_t2p_l260_14554628c3_3, local_t2p_l261_2cf8e99793_4, local_t2p_l262_1a84a42345_5, local_t2p_l263_8a9df07565_6):
    "Generated function: fn_packages_client_store_src_client_index_t_cbac214de9"
    global _linked_fn_packages_client_store_src_client_index_t_cbac214de9, unit_11a149723aa0
    if not _linked_fn_packages_client_store_src_client_index_t_cbac214de9:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        _linked_fn_packages_client_store_src_client_index_t_cbac214de9 = True
    with state._heap.frame(state, (local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, local_t2p_l259_a965fa378c_2, local_t2p_l260_14554628c3_3, local_t2p_l261_2cf8e99793_4, local_t2p_l262_1a84a42345_5, local_t2p_l263_8a9df07565_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l257_5f50f1db47_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l258_e93f55970c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l259_a965fa378c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l263_8a9df07565_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l260_14554628c3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l261_2cf8e99793_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_11a149723aa0.fn_packages_client_store_src_client_index_t_44af064603(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_src_client_index_t_80e1d5a750 = False
def fn_packages_client_store_src_client_index_t_80e1d5a750(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4):
    "Generated function: fn_packages_client_store_src_client_index_t_80e1d5a750"
    global _linked_fn_packages_client_store_src_client_index_t_80e1d5a750, unit_14bbb1ffb5c4, unit_3c42c83b68ad, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_src_client_index_t_80e1d5a750:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_2 as unit_14bbb1ffb5c4
        from pcc_npm_immer.units.dist import immer_5af9cbcc5a as unit_3c42c83b68ad
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_src_client_index_t_80e1d5a750 = True
    with state._heap.frame(state, (local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l384_0b8bfe78f7_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l389_3da7494dc8_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l389_3da7494dc8_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "setState"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1223_d42a7feef2(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l390_a7b6cdc305_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l389_3da7494dc8_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l390_a7b6cdc305_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l391_0a6d4143c5_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l391_0a6d4143c5_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l391_0a6d4143c5_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l389_3da7494dc8_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l390_a7b6cdc305_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = state.global_______npm_catalog_evidence_20261017_cach_e7708c86d2.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("produce")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("produce")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_37 = local_t2p_l384_0b8bfe78f7_0.get()
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                                            _stmt_stack[-1].append(value_39)
                                            local_t2p_l392_0156687b58_39 = value_39
                                            _roots.scopes[-1].append(local_t2p_l392_0156687b58_39)
                                        with _roots.heap.statement_context:
                                            value_41 = local_t2p_l392_0156687b58_39
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = "getState"
                                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1223_d42a7feef2(state, value_42, value_45)
                                            _stmt_stack[-1].append(value_46)
                                            local_t2p_l393_684f42a4bb_46 = value_46
                                            _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_46)
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l392_0156687b58_39
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = local_t2p_l393_684f42a4bb_46
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_49, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            local_t2p_l394_ee865972b1_52 = value_52
                                            _roots.scopes[-1].append(local_t2p_l394_ee865972b1_52)
                                        value_54 = local_t2p_l394_ee865972b1_52
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l392_0156687b58_39
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l393_684f42a4bb_46
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        def value_60():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_61 = _Vector([], 0)
                                                    local_t2p_l395_a63f6b0a08_61 = _roots.bind(_Cell(value_61))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_63 = _roots.keep(local_t2p_l395_a63f6b0a08_61)
                                                value_64 = value_63
                                            return value_64
                                        value_65 = _roots.keep(value_60())
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsCallPropertyMember_1263_ff835f8495(state, value_55, value_57, value_59, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = value_67
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("")
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("")
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(True)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l388_6f31287587_4.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    def value_77(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_14bbb1ffb5c4.fn_packages_client_store_src_client_index_t_dd62ab8e5d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_78 = capture0.get()
                                            value_79 = _storage._copy_1aae260824799b(value_78, True)
                                            value_80 = _Cell(value_79)
                                            return value_77(value_80)
                                        return _Function(unit_14bbb1ffb5c4.fn_packages_client_store_src_client_index_t_dd62ab8e5d, invoke, clone, state._function_code(unit_14bbb1ffb5c4.fn_packages_client_store_src_client_index_t_dd62ab8e5d), (state, capture0,))
                                    value_81 = _roots.keep(value_77(value_76))
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_70, value_71, value_72, value_73, value_74, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _roots.keep(_Vector([value_69, value_84], 2))
                                    local_t2p_l396_9ca710b6bd_85 = _roots.bind(_Cell(value_85))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_87 = _roots.keep(local_t2p_l396_9ca710b6bd_85)
                                value_88 = value_87
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell("produce")
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_34, value_36, value_89, value_90, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = True
                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_94,))
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _roots.keep(_Vector([value_93, value_96], 2))
                            local_t2p_l397_42544d1d8d_97 = _roots.bind(_Cell(value_97))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_99 = _roots.keep(local_t2p_l397_42544d1d8d_97)
                        value_100 = value_99
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsCallPropertyMember_1263_ff835f8495(state, value_24, value_26, value_28, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_104)
                return value_104
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
