# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d = False
def fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d"
    global _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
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
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_16)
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
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_21)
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
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_25, value_26)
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
                                                    value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_36, value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsToStringChecked_132111__743ac80b4c(state, value_40)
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
                                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_46,))
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_382880____0f4105e0d5(state, value_44, value_48)
                                                    value_50 = value_49
                                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_50,))
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_52)
                                                    value_54 = not (value_53)
                                                    value_55 = value_54
                                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_55,))
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_57)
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
                                                            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_65,))
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_64, value_67)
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
                                                            value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_71, value_73)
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
                                                                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_83,))
                                                                        _stmt_stack[-1].append(value_84)
                                                                        value_85 = _Cell(value_84)
                                                                        _stmt_stack[-1].append(value_85)
                                                                        value_86 = local_t2p_l4_683efe3e44_3.get()
                                                                        _stmt_stack[-1].append(value_86)
                                                                        value_87 = _Cell(value_86)
                                                                        _stmt_stack[-1].append(value_87)
                                                                        value_88 = local_t2p_l10_bfb1783f2d_41
                                                                        value_89 = value_88
                                                                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_89,))
                                                                        _stmt_stack[-1].append(value_90)
                                                                        value_91 = _Cell(value_90)
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_347442____34933a6d4f(state, value_87, value_91)
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = _Cell(value_92)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = _roots.keep(_Vector([value_85, value_93], 2))
                                                                        local_t2p_l14_1e0578a88a_94 = _roots.bind(_Cell(value_94))
                                                                    value_96 = _roots.keep(local_t2p_l14_1e0578a88a_94)
                                                                    value_97 = value_96
                                                                value_98 = _Cell(value_97)
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = _Cell(value_99)
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = _roots.keep(_Vector([value_100], 1))
                                                                local_t2p_l15_c11a0aeb31_101 = _roots.bind(_Cell(value_101))
                                                            value_103 = _roots.keep(local_t2p_l15_c11a0aeb31_101)
                                                            value_104 = value_103
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_77, value_79, value_81, value_105)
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
                                                    value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_111,))
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell(True)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_343649____fed1b90d65(state, value_109, value_113, value_114)
                                                    value_116 = value_115
                                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_116,))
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
                                                    value_124 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_120, value_123)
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
                                if value_30.type_key == "_exception_1aae260824799b":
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
                                                            value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_130)
                                                    value_128()
                                                except _Thrown as value_127:
                                                    if value_127.type_key == "_exception_1aae260824799b":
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
                                            raise _Thrown("_exception_1aae260824799b", value_133, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                        value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_135)
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
                local_t2p_l61_2f58a2b6a6_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l61_2f58a2b6a6_11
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
                local_t2p_l63_db453540ac_99 = _roots.bind(_Cell(value_99))
            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l63_db453540ac_99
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
def fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468 = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l65_f9c133897b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_17, value_18)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ce06e64a7b = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ce06e64a7b(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ce06e64a7b"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ce06e64a7b, unit_232313f05355, unit_5286cd2fb179, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ce06e64a7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ce06e64a7b = True
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l326_c078a6d1d4_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("context")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l327_e6eb69a503_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l327_e6eb69a503_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "emit"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l328_670452ffce_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l328_670452ffce_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l327_e6eb69a503_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l328_670452ffce_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l329_66e44cccec_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l329_66e44cccec_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l329_66e44cccec_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l327_e6eb69a503_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l328_670452ffce_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = "loader/partial-dispose"
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_29,))
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l326_c078a6d1d4_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l326_c078a6d1d4_1.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("legacy_4619")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = True
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_41,))
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_31, value_35, value_40, value_43], 4))
                            local_t2p_l330_a7a556d2e6_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l330_a7a556d2e6_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_24, value_26, value_28, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l326_c078a6d1d4_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0):
                    def invoke(argument1):
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_61c6a84e55(state, capture0, _Cell(argument1))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        return value_55(value_57)
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_61c6a84e55, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_61c6a84e55), (state, capture0,))
                value_58 = _roots.keep(value_55(value_54))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5729298749 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5729298749(state, local_t2p_l465_674f3ec0aa_0, local_t2p_l466_b2a921a891_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5729298749"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5729298749, unit_61a42b034eaa, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5729298749:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5729298749 = True
    with state._heap.frame(state, (local_t2p_l465_674f3ec0aa_0, local_t2p_l466_b2a921a891_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l466_b2a921a891_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = False
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l466_b2a921a891_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l465_674f3ec0aa_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19(state, local_t2p_l483_22f2ebc3d5_0, local_t2p_l484_6f79ce13b2_1, local_t2p_l485_5c45851d91_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19, unit_40369aa6799f, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19 = True
    with state._heap.frame(state, (local_t2p_l483_22f2ebc3d5_0, local_t2p_l484_6f79ce13b2_1, local_t2p_l485_5c45851d91_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l484_6f79ce13b2_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l485_5c45851d91_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l486_cac44bebe9_8 = value_8
                _roots.scopes[-1].append(local_t2p_l486_cac44bebe9_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l486_cac44bebe9_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("@t2:async:4544:4574:parameterInput")
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l485_5c45851d91_2.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_13, value_14, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l486_cac44bebe9_8
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("@t2:async:4576:4590:parameterInput")
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l485_5c45851d91_2.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_25, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_22, value_23, value_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l486_cac44bebe9_8
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("@t2:async:4592:4605:parameterInput")
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l485_5c45851d91_2.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(2.0)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_31, value_32, value_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l486_cac44bebe9_8
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("options_4544")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("options")
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(True)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_40, value_41, value_42, value_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l486_cac44bebe9_8
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("create_4576")
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("create")
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_46, value_47, value_48, value_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l486_cac44bebe9_8
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("force_4592")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("force")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(True)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_52, value_53, value_54, value_55)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l486_cac44bebe9_8
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l483_22f2ebc3d5_0.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            def value_61(capture0):
                                def invoke(argument1):
                                    return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c(state, capture0, _Cell(argument1))
                                def clone():
                                    value_62 = capture0.get()
                                    value_63 = _Cell(value_62)
                                    return value_61(value_63)
                                return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c), (state, capture0,))
                            value_64 = _roots.keep(value_61(value_60))
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_58, value_65)
                            _stmt_stack[-1].append(value_66)
                            raise _Return(value_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l487_b0a398fc1c_66 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l486_cac44bebe9_8
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l487_b0a398fc1c_66.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_69, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l486_cac44bebe9_8
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    raise _Return(value_75)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_a91ca4bf6f = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_a91ca4bf6f(state, local_t2p_l728_caa1846780_0, local_t2p_l729_b24802e782_1, local_t2p_l730_a369769739_2, local_t2p_l731_e461b371ea_3, local_t2p_l732_e28acc78b3_4):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_a91ca4bf6f"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_a91ca4bf6f, unit_4510969f2f81
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_a91ca4bf6f:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_a91ca4bf6f = True
    with state._heap.frame(state, (local_t2p_l728_caa1846780_0, local_t2p_l729_b24802e782_1, local_t2p_l730_a369769739_2, local_t2p_l731_e461b371ea_3, local_t2p_l732_e28acc78b3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l728_caa1846780_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l732_e28acc78b3_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l729_b24802e782_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l730_a369769739_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_fn_fa8403164c(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1(state, local_t2p_l824_24222d541b_0, local_t2p_l825_ee2860b1a6_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1 = True
    with state._heap.frame(state, (local_t2p_l824_24222d541b_0, local_t2p_l825_ee2860b1a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l825_ee2860b1a6_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l825_ee2860b1a6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l824_24222d541b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21927979ba = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_21927979ba(state, local_t2p_l826_eb84f48600_0, local_t2p_l827_cb9fe9de61_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_21927979ba"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21927979ba, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21927979ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21927979ba = True
    with state._heap.frame(state, (local_t2p_l826_eb84f48600_0, local_t2p_l827_cb9fe9de61_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l827_cb9fe9de61_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l827_cb9fe9de61_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l828_23cbb029ff_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l828_23cbb029ff_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l828_23cbb029ff_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_patchContext"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l829_99e41982d7_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l829_99e41982d7_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l828_23cbb029ff_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l829_99e41982d7_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l830_503ec3ddf1_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l830_503ec3ddf1_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l830_503ec3ddf1_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l828_23cbb029ff_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l829_99e41982d7_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = _Vector([], 0)
                                    local_t2p_l831_ccd751c3fb_28 = _roots.bind(_Cell(value_28))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_30 = _roots.keep(local_t2p_l831_ccd751c3fb_28)
                                value_31 = value_30
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l832_11000a4a39_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l832_11000a4a39_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l827_cb9fe9de61_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l826_eb84f48600_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        return value_48(value_50)
                    return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_d8602a5fd1), (state, capture0,))
                value_51 = _roots.keep(value_48(value_47))
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_52)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4787c818f8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4787c818f8(state, local_t2p_l870_1c97df3b8c_0, local_t2p_l871_93477ab4a2_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4787c818f8"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4787c818f8, unit_2ba5cc3acfc5, unit_61a42b034eaa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4787c818f8:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4787c818f8 = True
    with state._heap.frame(state, (local_t2p_l870_1c97df3b8c_0, local_t2p_l871_93477ab4a2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l871_93477ab4a2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l870_1c97df3b8c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l871_93477ab4a2_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l870_1c97df3b8c_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_b1ce769c4d(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_b1ce769c4d, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_b1ce769c4d), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
