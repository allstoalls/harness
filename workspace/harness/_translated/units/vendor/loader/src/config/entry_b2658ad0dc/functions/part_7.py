# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d = False
def fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d"
    global _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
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
                local_t2p_l6_67104717c4_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l6_67104717c4_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l7_cf2c831fd4_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l7_cf2c831fd4_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l5_b0cb50bf84_4.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l8_73d7c64049_22 = _roots.bind(_Cell(value_22))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8_73d7c64049_22.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(0.0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_25, value_26)
                        local_t2p_l9_48b1474cb7_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_31 = local_t2p_l9_48b1474cb7_27
                                            value_32 = value_31 >= 0.0
                                            value_33 = value_32
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_33:
                                            break
                                        try:
                                            def value_34():
                                                nonlocal local_t2p_l9_48b1474cb7_27
                                                _stmt_stack.append([])
                                                try:
                                                    value_35 = local_t2p_l8_73d7c64049_22.get()
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = _Cell(value_35)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = local_t2p_l9_48b1474cb7_27
                                                    value_38 = _Cell(value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_36, value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_40)
                                                    local_t2p_l10_bfb1783f2d_41 = value_41
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_43 = local_t2p_l4_683efe3e44_3.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = _Cell(value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = local_t2p_l10_bfb1783f2d_41
                                                    value_46 = value_45
                                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_44, value_48)
                                                    value_50 = value_49
                                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                                                    value_54 = not (value_53)
                                                    value_55 = value_54
                                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                                                    if value_58:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_59 = local_t2p_l6_67104717c4_8.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = _Cell(value_59)
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                                                            _stmt_stack[-1].append(value_61)
                                                            local_t2p_l11_3de17e38ad_61 = value_61
                                                            _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_61)
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l11_3de17e38ad_61
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = "push"
                                                            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            local_t2p_l12_ce5cecb714_68 = value_68
                                                            _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_68)
                                                        with _roots.heap.statement_context:
                                                            value_70 = local_t2p_l11_3de17e38ad_61
                                                            value_71 = _Cell(value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = local_t2p_l12_ce5cecb714_68
                                                            value_73 = _Cell(value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            local_t2p_l13_7c5e0b83ce_74 = value_74
                                                            _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_74)
                                                        value_76 = local_t2p_l13_7c5e0b83ce_74
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l11_3de17e38ad_61
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l12_ce5cecb714_68
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_82 = local_t2p_l10_bfb1783f2d_41
                                                                        value_83 = value_82
                                                                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                                                                        _stmt_stack[-1].append(value_84)
                                                                        value_85 = _Cell(value_84)
                                                                        _stmt_stack[-1].append(value_85)
                                                                        value_86 = local_t2p_l4_683efe3e44_3.get()
                                                                        _stmt_stack[-1].append(value_86)
                                                                        value_87 = _Cell(value_86)
                                                                        _stmt_stack[-1].append(value_87)
                                                                        value_88 = local_t2p_l10_bfb1783f2d_41
                                                                        value_89 = value_88
                                                                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                                                        _stmt_stack[-1].append(value_90)
                                                                        value_91 = _Cell(value_90)
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_87, value_91)
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = _Cell(value_92)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = _roots.keep(_Vector([value_85, value_93], 2))
                                                                        local_t2p_l14_1e0578a88a_94 = _roots.bind(_Cell(value_94))
                                                                    value_96 = _roots.keep(local_t2p_l14_1e0578a88a_94)
                                                                    value_97 = value_96
                                                                value_98 = _Cell(value_97)
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = _Cell(value_99)
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = _roots.keep(_Vector([value_100], 1))
                                                                local_t2p_l15_c11a0aeb31_101 = _roots.bind(_Cell(value_101))
                                                            value_103 = _roots.keep(local_t2p_l15_c11a0aeb31_101)
                                                            value_104 = value_103
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = value_106
                                                _stmt_stack.append([])
                                                try:
                                                    value_108 = local_t2p_l4_683efe3e44_3.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l10_bfb1783f2d_41
                                                    value_111 = value_110
                                                    value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell(True)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_109, value_113, value_114)
                                                    value_116 = value_115
                                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
                                                    _stmt_stack[-1].append(value_117)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_118():
                                                nonlocal local_t2p_l9_48b1474cb7_27
                                                _stmt_stack.append([])
                                                try:
                                                    value_119 = local_t2p_l8_73d7c64049_22.get()
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _Cell(value_119)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = local_t2p_l9_48b1474cb7_27
                                                    value_122 = value_121 + 1.0
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_120, value_123)
                                                    local_t2p_l9_48b1474cb7_27 = value_124
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_118()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_30:
                                if value_30.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l16_0ee134e0ea_124 = _roots.bind(_Cell(value_30.value))
                                        with _roots.heap.statement_context:
                                            value_126 = None
                                            try:
                                                try:
                                                    def value_128():
                                                        nonlocal local_t2p_l9_48b1474cb7_27
                                                        with _roots.heap.statement_context:
                                                            value_129 = local_t2p_l8_73d7c64049_22.get()
                                                            _stmt_stack[-1].append(value_129)
                                                            value_130 = _Cell(value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_130)
                                                    value_128()
                                                except _Thrown as value_127:
                                                    if value_127.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l17_abcbcd630c_131 = _roots.bind(_Cell(value_127.value))
                                                    else:
                                                        raise
                                            except BaseException as value_127:
                                                value_126 = value_127
                                            if not isinstance(value_126, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_126):
                                                        pass
                                                except BaseException as value_127:
                                                    value_126 = value_127
                                            if value_126 is not None:
                                                raise value_126
                                        _stmt_stack.append([])
                                        try:
                                            value_133 = local_t2p_l16_0ee134e0ea_124.get()
                                            _stmt_stack[-1].append(value_133)
                                            raise _Thrown("_exception_e18b50ad06c684", value_133, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_30:
                            value_29 = value_30
                        if not isinstance(value_29, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_29):
                                    _stmt_stack.append([])
                                    try:
                                        value_134 = local_t2p_l8_73d7c64049_22.get()
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_135)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_30:
                                value_29 = value_30
                        if value_29 is not None:
                            raise value_29
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l6_67104717c4_8.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                _stmt_stack[-1].append(value_139)
                raise _Return(value_139)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_140)
                raise _Return(value_140)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173, unit_02e8c38ac988, unit_5eff9a3dc39c, unit_8708833b1cd3, unit_b6c9d80ab5be, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config import diff_7af47fbe1c as unit_b6c9d80ab5be
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
                value_10 = _Cell(value_9)
                value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
                local_t2p_l62_b3013a9588_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l62_b3013a9588_11
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89, unit_2ba5cc3acfc5, unit_5050791fda55, unit_5286cd2fb179, unit_5f1acd6a945c, unit_73fb79184e9a, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Context")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc(state)
                    def clone():
                        return value_3()
                    return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ValidationError")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc(state)
                    def clone():
                        return value_10()
                    return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("deepEqual")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
                    def clone():
                        return value_17()
                    return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("isNullable")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
                    def clone():
                        return value_24()
                    return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("updateVolatile")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
                    def clone():
                        return value_31()
                    return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("volatileEntries")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
                    def clone():
                        return value_38()
                    return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("EntryTree")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./tree.ts")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65(state)
                    def clone():
                        return value_45()
                    return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("ModuleNotFoundError")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("./tree.ts")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65(state)
                    def clone():
                        return value_52()
                    return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("evaluate")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
                    def clone():
                        return value_59()
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("formatIssues")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_65)
                def value_66():
                    def invoke():
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
                    def clone():
                        return value_66()
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_64, value_65, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("formatLocation")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_72)
                def value_73():
                    def invoke():
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
                    def clone():
                        return value_73()
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
                value_74 = _roots.keep(value_73())
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_71, value_72, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("isJsExpr")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_79)
                def value_80():
                    def invoke():
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
                    def clone():
                        return value_80()
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
                value_81 = _roots.keep(value_80())
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_78, value_79, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("relocate")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_86)
                def value_87():
                    def invoke():
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
                    def clone():
                        return value_87()
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
                value_88 = _roots.keep(value_87())
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_85, value_86, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("equalExceptVolatile")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("./diff.ts")
                _stmt_stack[-1].append(value_93)
                def value_94():
                    def invoke():
                        return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361(state)
                    def clone():
                        return value_94()
                    return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361), (state, ))
                value_95 = _roots.keep(value_94())
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_92, value_93, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56, value_63, value_70, value_77, value_84, value_91, value_98], 14))
                local_t2p_l64_adcd6ff785_99 = _roots.bind(_Cell(value_99))
            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l64_adcd6ff785_99
                _roots.operands[0].append(value_101)
                return value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468 = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l66_5e235f308e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l68_7c1e8a52bd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l65_f9c133897b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l68_7c1e8a52bd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l68_7c1e8a52bd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59 = True
    with state._heap.frame(state, (local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l199_7c77063e68_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("name_4230")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l199_7c77063e68_3.get()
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
                value_13 = local_t2p_l199_7c77063e68_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l196_c7afb23433_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l197_205f8a75d2_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l198_da5bf2b888_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096(state, local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l235_26c22d455c_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096 = True
    with state._heap.frame(state, (local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l235_26c22d455c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l235_26c22d455c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("fiber_4182")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("fiber")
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
                value_11 = local_t2p_l235_26c22d455c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l232_30d45adcf1_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l233_e0ea624ee3_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l234_99f8724dff_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef = True
    with state._heap.frame(state, (local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("volatileOnly_5316")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l357_942e417ea2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55, unit_232313f05355, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b6c9d80ab5be, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config import diff_7af47fbe1c as unit_b6c9d80ab5be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55 = True
    with state._heap.frame(state, (local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l360_0fb3d2e78f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l360_0fb3d2e78f_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("changes_5057")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("length")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = 1.0
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l361_5f6d7b4964_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_20 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_20:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                                    if value_23:
                                        def value_24():
                                            _stmt_stack.append([])
                                            try:
                                                value_25 = local_t2p_l360_0fb3d2e78f_1.get()
                                                _stmt_stack[-1].append(value_25)
                                                value_26 = _Cell(value_25)
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell("changes_5057")
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, value_27)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = _Cell(value_28)
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = 0.0
                                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = _Cell(value_31)
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_29, value_32)
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = _Cell(value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = "config"
                                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_34, value_37)
                                                value_39 = value_38
                                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                                                _stmt_stack[-1].append(value_40)
                                                local_t2p_l361_5f6d7b4964_18.value = value_40
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_24()
                                    else:
                                        def value_41():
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
                                        value_41()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                                    if value_44:
                                        def value_45():
                                            _stmt_stack.append([])
                                            try:
                                                value_46 = local_t2p_l360_0fb3d2e78f_1.get()
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = _Cell(value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell("fiber")
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _Cell("state")
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = 2.0
                                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_55, value_58)
                                                value_60 = value_59
                                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                                                _stmt_stack[-1].append(value_61)
                                                local_t2p_l361_5f6d7b4964_18.value = value_61
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_45()
                                    else:
                                        def value_62():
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
                                        value_62()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_63 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                                    if value_65:
                                        def value_66():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_67 = _Cell("Object")
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(True)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_67, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        local_t2p_l362_879b73cb89_69 = value_69
                                                        _roots.scopes[-1].append(local_t2p_l362_879b73cb89_69)
                                                    with _roots.heap.statement_context:
                                                        value_71 = local_t2p_l362_879b73cb89_69
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = "getPrototypeOf"
                                                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_72, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        local_t2p_l363_609a962c3d_76 = value_76
                                                        _roots.scopes[-1].append(local_t2p_l363_609a962c3d_76)
                                                    with _roots.heap.statement_context:
                                                        value_78 = local_t2p_l362_879b73cb89_69
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l363_609a962c3d_76
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_79, value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        local_t2p_l364_986e6144f4_82 = value_82
                                                        _roots.scopes[-1].append(local_t2p_l364_986e6144f4_82)
                                                    value_84 = local_t2p_l364_986e6144f4_82
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = local_t2p_l362_879b73cb89_69
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l363_609a962c3d_76
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_90 = local_t2p_l360_0fb3d2e78f_1.get()
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell("ctx")
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_93, value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _roots.keep(_Vector([value_96], 1))
                                                            local_t2p_l365_dc11485d25_97 = _roots.bind(_Cell(value_97))
                                                        value_99 = _roots.keep(local_t2p_l365_dc11485d25_97)
                                                        value_100 = value_99
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_85, value_87, value_89, value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = value_102
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = local_t2p_l360_0fb3d2e78f_1.get()
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = _Cell("parent")
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell("ctx")
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_104, value_114)
                                                value_116 = value_115
                                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
                                                _stmt_stack[-1].append(value_117)
                                                local_t2p_l361_5f6d7b4964_18.value = value_117
                                        value_66()
                                    else:
                                        def value_118():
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
                                        value_118()
                                with _roots.heap.statement_context:
                                    value_119 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_120)
                                    if value_121:
                                        def value_122():
                                            with _roots.heap.statement_context:
                                                value_123 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = _Cell("equalExceptVolatile")
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = _Cell("equalExceptVolatile")
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_124, value_125, value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = _Cell(value_127)
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_131 = local_t2p_l360_0fb3d2e78f_1.get()
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell("legacy_4640")
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_132, value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell("config")
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_135, value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = local_t2p_l360_0fb3d2e78f_1.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell("options")
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_142, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = _Cell("config")
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l360_0fb3d2e78f_1.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell("fiber")
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_152, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = _Cell("runtime")
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                local_t2p_l366_a68c10f84e_157 = value_157
                                                                _roots.scopes[-1].append(local_t2p_l366_a68c10f84e_157)
                                                            value_159 = local_t2p_l366_a68c10f84e_157
                                                            value_160 = value_159.tag
                                                            value_161 = value_160 == 0
                                                            value_162 = value_161
                                                            if not value_161:
                                                                value_163 = local_t2p_l366_a68c10f84e_157
                                                                value_164 = value_163.tag
                                                                value_165 = value_164 == 1
                                                                value_162 = value_165
                                                            if value_162:
                                                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_167)
                                                                value_166 = value_167
                                                            else:
                                                                value_168 = local_t2p_l366_a68c10f84e_157
                                                                value_169 = _Cell(value_168)
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = _Cell("Config")
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                                _stmt_stack[-1].append(value_171)
                                                                value_166 = value_171
                                                            value_172 = _roots.keep(value_166)
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _roots.keep(_Vector([value_138, value_148, value_173], 3))
                                                        local_t2p_l367_14d9630820_174 = _roots.bind(_Cell(value_174))
                                                    value_176 = _roots.keep(local_t2p_l367_14d9630820_174)
                                                    value_177 = value_176
                                                value_178 = _Cell(value_177)
                                                _stmt_stack[-1].append(value_178)
                                                value_179 = _Cell("equalExceptVolatile")
                                                _stmt_stack[-1].append(value_179)
                                                value_180 = _Cell(True)
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_128, value_130, value_178, value_179, value_180)
                                                _stmt_stack[-1].append(value_181)
                                                local_t2p_l361_5f6d7b4964_18.value = value_181
                                        value_122()
                                    else:
                                        def value_182():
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
                                        value_182()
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
                    value_183 = local_t2p_l361_5f6d7b4964_18.get()
                    _stmt_stack[-1].append(value_183)
                    value_184 = value_183
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_185)
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l360_0fb3d2e78f_1.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l359_4d42653e51_0.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                def value_191(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef(state, capture0, _Cell(argument1))
                    def clone():
                        value_192 = capture0.get()
                        value_193 = _Cell(value_192)
                        return value_191(value_193)
                    return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef), (state, capture0,))
                value_194 = _roots.keep(value_191(value_190))
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_188, value_195)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa, unit_61a42b034eaa, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa = True
    with state._heap.frame(state, (local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l418_86f5d81ddc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l418_86f5d81ddc_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("fiber")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l419_2e543eb58d_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l419_2e543eb58d_10
                    value_13 = value_12.tag
                    value_14 = value_13 == 0
                    value_15 = value_14
                    if not value_14:
                        value_16 = local_t2p_l419_2e543eb58d_10
                        value_17 = value_16.tag
                        value_18 = value_17 == 1
                        value_15 = value_18
                    if value_15:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_20)
                        value_19 = value_20
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_21 = local_t2p_l419_2e543eb58d_10
                                local_t2p_l420_2323411c5e_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l420_2323411c5e_21)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l420_2323411c5e_21
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = "dispose"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l421_8683cd7679_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l421_8683cd7679_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l420_2323411c5e_21
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l421_8683cd7679_28
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l422_e0d8907585_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l422_e0d8907585_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l422_e0d8907585_34
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l420_2323411c5e_21
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l421_8683cd7679_28
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = _Vector([], 0)
                                    local_t2p_l423_fc274b76e1_42 = _roots.bind(_Cell(value_42))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = _roots.keep(local_t2p_l423_fc274b76e1_42)
                                value_45 = value_44
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = value_47
                        value_19 = value_48
                    value_49 = _roots.keep(value_19)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l418_86f5d81ddc_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l417_d86c330bbb_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0):
                    def invoke(argument1):
                        return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f(state, capture0, _Cell(argument1))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        return value_56(value_58)
                    return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f), (state, capture0,))
                value_59 = _roots.keep(value_56(value_55))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_60)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235(state, local_t2p_l426_7af04a8f4d_0, local_t2p_l427_7597dba74e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235, unit_61a42b034eaa, unit_978244ecfe9e, unit_a28d0c353178, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235 = True
    with state._heap.frame(state, (local_t2p_l426_7af04a8f4d_0, local_t2p_l427_7597dba74e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l427_7597dba74e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l427_7597dba74e_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l426_7af04a8f4d_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l427_7597dba74e_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l426_7af04a8f4d_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a(state, local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a, unit_28da8ff7f522, unit_4d89f1d7a209, unit_5286cd2fb179, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f2de9e85d636, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a = True
    with state._heap.frame(state, (local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l754_13cbea76dc_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("fiber")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l755_ee96717f92_8 = _roots.bind(_Cell(value_8))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l755_ee96717f92_8.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10.tag
                    value_12 = value_11 == 0
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l755_ee96717f92_8.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = value_14.tag
                        value_16 = value_15 == 1
                        value_13 = value_16
                    if value_13:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_17 = value_18
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_19():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_20 = local_t2p_l755_ee96717f92_8.get()
                                                    local_t2p_l756_af3588b420_20 = value_20
                                                    _roots.scopes[-1].append(local_t2p_l756_af3588b420_20)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_22 = local_t2p_l756_af3588b420_20
                                                    value_23 = _Cell(value_22)
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = "await"
                                                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = _Cell(value_25)
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                                                    _stmt_stack[-1].append(value_27)
                                                    local_t2p_l757_7ae637eae5_27 = value_27
                                                    _roots.scopes[-1].append(local_t2p_l757_7ae637eae5_27)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_29 = local_t2p_l756_af3588b420_20
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = local_t2p_l757_7ae637eae5_27
                                                    value_32 = _Cell(value_31)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                                                    _stmt_stack[-1].append(value_33)
                                                    local_t2p_l758_dbb6fcd482_33 = value_33
                                                    _roots.scopes[-1].append(local_t2p_l758_dbb6fcd482_33)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_35 = local_t2p_l758_dbb6fcd482_33
                                                value_36 = _Cell(value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = local_t2p_l756_af3588b420_20
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = local_t2p_l757_7ae637eae5_27
                                                value_40 = _Cell(value_39)
                                                _stmt_stack[-1].append(value_40)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_41 = _Vector([], 0)
                                                        local_t2p_l759_cb36c8a1f3_41 = _roots.bind(_Cell(value_41))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_43 = _roots.keep(local_t2p_l759_cb36c8a1f3_41)
                                                    value_44 = value_43
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = value_46
                                            return value_47
                                        value_48 = _roots.keep(value_19())
                                        local_t2p_l760_affd952862_48 = value_48
                                        _roots.scopes[-1].append(local_t2p_l760_affd952862_48)
                                    _stmt_stack.append([])
                                    try:
                                        value_50 = local_t2p_l760_affd952862_48
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = "catch"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                                        _stmt_stack[-1].append(value_55)
                                        local_t2p_l761_f1fa3d661f_55 = value_55
                                        _roots.scopes[-1].append(local_t2p_l761_f1fa3d661f_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_57 = local_t2p_l760_affd952862_48
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l761_f1fa3d661f_55
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        local_t2p_l762_958dc011ef_61 = value_61
                                        _roots.scopes[-1].append(local_t2p_l762_958dc011ef_61)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_63 = local_t2p_l762_958dc011ef_61
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l760_affd952862_48
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l761_f1fa3d661f_55
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_69 = _Cell("")
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell("")
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(False)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell(True)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = local_t2p_l753_373fe7cb50_0.get()
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            def value_76(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_77 = capture0.get()
                                                    value_78 = _Cell(value_77)
                                                    return value_76(value_78)
                                                return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4), (state, capture0,))
                                            value_79 = _roots.keep(value_76(value_75))
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _roots.keep(_Vector([value_82], 1))
                                            local_t2p_l763_8a8c0ae1d2_83 = _roots.bind(_Cell(value_83))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_85 = _roots.keep(local_t2p_l763_8a8c0ae1d2_83)
                                        value_86 = value_85
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = value_88
                                local_t2p_l764_cc48d4c60a_89 = value_89
                                _roots.scopes[-1].append(local_t2p_l764_cc48d4c60a_89)
                            _stmt_stack.append([])
                            try:
                                value_91 = local_t2p_l764_cc48d4c60a_89
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = "finally"
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                _stmt_stack[-1].append(value_96)
                                local_t2p_l765_375e29e749_96 = value_96
                                _roots.scopes[-1].append(local_t2p_l765_375e29e749_96)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l764_cc48d4c60a_89
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l765_375e29e749_96
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                _stmt_stack[-1].append(value_102)
                                local_t2p_l766_b9767ceb6a_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l766_b9767ceb6a_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_104 = local_t2p_l766_b9767ceb6a_102
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l764_cc48d4c60a_89
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l765_375e29e749_96
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_110 = _Cell("")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell("")
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(False)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(True)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l753_373fe7cb50_0.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l754_13cbea76dc_1.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    def value_121(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_122 = capture0.get()
                                            value_123 = _Cell(value_122)
                                            value_124 = capture1.get()
                                            value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                            value_126 = _Cell(value_125)
                                            return value_121(value_123, value_126)
                                        return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc), (state, capture0, capture1,))
                                    value_127 = _roots.keep(value_121(value_116, value_120))
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_110, value_111, value_112, value_113, value_114, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _roots.keep(_Vector([value_130], 1))
                                    local_t2p_l767_4e0b331f2b_131 = _roots.bind(_Cell(value_131))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_133 = _roots.keep(local_t2p_l767_4e0b331f2b_131)
                                value_134 = value_133
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = value_136
                        value_17 = value_137
                    value_138 = _roots.keep(value_17)
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l754_13cbea76dc_1.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l753_373fe7cb50_0.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                def value_143(capture0):
                    def invoke(argument1):
                        return unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932(state, capture0, _Cell(argument1))
                    def clone():
                        value_144 = capture0.get()
                        value_145 = _Cell(value_144)
                        return value_143(value_145)
                    return _Function(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932, invoke, clone, state._function_code(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932), (state, capture0,))
                value_146 = _roots.keep(value_143(value_142))
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_140, value_147)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5 = False
def fn_vendor_loader_src_config_entry_ts__initi_519189bab5(state) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts__initi_519189bab5"
    global _linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5, unit_2ba5cc3acfc5
    if not _linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        _linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63(state)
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
