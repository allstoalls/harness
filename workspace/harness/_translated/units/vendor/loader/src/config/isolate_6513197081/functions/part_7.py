# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b = False
def fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b"
    global _linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4,)) as _roots:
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
                                local_t2p_l38_1ba6fabe56_8 = value_8
                                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_8)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l38_1ba6fabe56_8
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = "ownKeys"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l39_f5e4bdac94_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_15)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l38_1ba6fabe56_8
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l39_f5e4bdac94_15
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l40_8779ef86a9_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = local_t2p_l40_8779ef86a9_21
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l38_1ba6fabe56_8
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l39_f5e4bdac94_15
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l36_817f2a98e4_3.get()
                                    value_30 = _Cell(value_29)
                                    value_31 = _Vector([value_30], 1)
                                    local_t2p_l41_2e65edf862_31 = _roots.bind(_Cell(value_31))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = _roots.keep(local_t2p_l41_2e65edf862_31)
                                value_34 = value_33
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l42_cf6373f4d7_39 = _roots.bind(_Cell(value_39))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l42_cf6373f4d7_39.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(0.0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_42, value_43)
                        local_t2p_l43_afdf41e8b9_44 = value_44
                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_48 = local_t2p_l43_afdf41e8b9_44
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
                                                nonlocal local_t2p_l43_afdf41e8b9_44
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_52 = local_t2p_l42_cf6373f4d7_39.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = local_t2p_l43_afdf41e8b9_44
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_53, value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        local_t2p_l44_98e87f3811_56 = value_56
                                                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_56)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_58 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_58)
                                                                value_59 = _Cell(True)
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                local_t2p_l45_43479e4ff3_60 = value_60
                                                                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_60)
                                                            with _roots.heap.statement_context:
                                                                value_62 = local_t2p_l45_43479e4ff3_60
                                                                value_63 = _Cell(value_62)
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = "deleteProperty"
                                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = _Cell(value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                local_t2p_l46_1d7e83e9bb_67 = value_67
                                                                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_67)
                                                            with _roots.heap.statement_context:
                                                                value_69 = local_t2p_l45_43479e4ff3_60
                                                                value_70 = _Cell(value_69)
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = local_t2p_l46_1d7e83e9bb_67
                                                                value_72 = _Cell(value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                local_t2p_l47_e24738c294_73 = value_73
                                                                _roots.scopes[-1].append(local_t2p_l47_e24738c294_73)
                                                            value_75 = local_t2p_l47_e24738c294_73
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = local_t2p_l45_43479e4ff3_60
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = local_t2p_l46_1d7e83e9bb_67
                                                            value_80 = _Cell(value_79)
                                                            _stmt_stack[-1].append(value_80)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_81 = local_t2p_l36_817f2a98e4_3.get()
                                                                    value_82 = _Cell(value_81)
                                                                    value_83 = local_t2p_l44_98e87f3811_56
                                                                    value_84 = _Cell(value_83)
                                                                    value_85 = _Vector([value_82, value_84], 2)
                                                                    local_t2p_l48_6e13c3f6c3_85 = _roots.bind(_Cell(value_85))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_87 = _roots.keep(local_t2p_l48_6e13c3f6c3_85)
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
                                                nonlocal local_t2p_l43_afdf41e8b9_44
                                                _stmt_stack.append([])
                                                try:
                                                    value_93 = local_t2p_l42_cf6373f4d7_39.get()
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = local_t2p_l43_afdf41e8b9_44
                                                    value_96 = value_95 + 1.0
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_94, value_97)
                                                    local_t2p_l43_afdf41e8b9_44 = value_98
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l49_dfa465f779_98 = _roots.bind(_Cell(value_47.value))
                                        with _roots.heap.statement_context:
                                            value_100 = None
                                            try:
                                                try:
                                                    def value_102():
                                                        nonlocal local_t2p_l43_afdf41e8b9_44
                                                        with _roots.heap.statement_context:
                                                            value_103 = local_t2p_l42_cf6373f4d7_39.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_104)
                                                    value_102()
                                                except _Thrown as value_101:
                                                    if value_101.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l50_a93244f920_105 = _roots.bind(_Cell(value_101.value))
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
                                            value_107 = local_t2p_l49_dfa465f779_98.get()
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
                                        value_108 = local_t2p_l42_cf6373f4d7_39.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_109)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l51_495981ac44_113 = value_113
                                _roots.scopes[-1].append(local_t2p_l51_495981ac44_113)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_115 = local_t2p_l51_495981ac44_113
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = "ownKeys"
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_116, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l52_4223434bf1_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_120)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l51_495981ac44_113
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l52_4223434bf1_120
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_123, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l53_5fc9cb59f5_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_126)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = local_t2p_l53_5fc9cb59f5_126
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l51_495981ac44_113
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l52_4223434bf1_120
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_134 = local_t2p_l37_91a9f6584d_4.get()
                                            local_t2p_l54_0591951947_134 = value_134
                                            _roots.scopes[-1].append(local_t2p_l54_0591951947_134)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_136 = local_t2p_l54_0591951947_134
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                                        if value_138:
                                            value_140 = local_t2p_l54_0591951947_134
                                            value_139 = value_140
                                        else:
                                            def value_141():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_142 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_142)
                                                        local_t2p_l55_88de113ff7_142 = value_142
                                                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_142)
                                                    value_144 = local_t2p_l55_88de113ff7_142
                                                    value_145 = value_144
                                                return value_145
                                            value_146 = _roots.keep(value_141())
                                            value_139 = value_146
                                        value_147 = _roots.keep(value_139)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _roots.keep(_Vector([value_148], 1))
                                    local_t2p_l56_3eec12e389_149 = _roots.bind(_Cell(value_149))
                                value_151 = _roots.keep(local_t2p_l56_3eec12e389_149)
                                value_152 = value_151
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_129, value_131, value_133, value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = value_154
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l57_b6d032597d_157 = _roots.bind(_Cell(value_157))
                    _stmt_stack.append([])
                    try:
                        value_159 = local_t2p_l57_b6d032597d_157.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(0.0)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_160, value_161)
                        local_t2p_l58_6c79e4146d_162 = value_162
                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_166 = local_t2p_l58_6c79e4146d_162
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
                                                nonlocal local_t2p_l58_6c79e4146d_162
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_170 = local_t2p_l57_b6d032597d_157.get()
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = _Cell(value_170)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = local_t2p_l58_6c79e4146d_162
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_171, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        local_t2p_l59_1390630493_174 = value_174
                                                        _roots.scopes[-1].append(local_t2p_l59_1390630493_174)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_176 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_176)
                                                                value_177 = _Cell(True)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_176, value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                local_t2p_l60_9f8a8b22eb_178 = value_178
                                                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_178)
                                                            with _roots.heap.statement_context:
                                                                value_180 = local_t2p_l60_9f8a8b22eb_178
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = "defineProperty"
                                                                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _Cell(value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_181, value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                local_t2p_l61_2f58a2b6a6_185 = value_185
                                                                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_185)
                                                            with _roots.heap.statement_context:
                                                                value_187 = local_t2p_l60_9f8a8b22eb_178
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = local_t2p_l61_2f58a2b6a6_185
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_188, value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                local_t2p_l62_b3013a9588_191 = value_191
                                                                _roots.scopes[-1].append(local_t2p_l62_b3013a9588_191)
                                                            value_193 = local_t2p_l62_b3013a9588_191
                                                            value_194 = _Cell(value_193)
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = local_t2p_l60_9f8a8b22eb_178
                                                            value_196 = _Cell(value_195)
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = local_t2p_l61_2f58a2b6a6_185
                                                            value_198 = _Cell(value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_199 = local_t2p_l36_817f2a98e4_3.get()
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = _Cell(value_199)
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = local_t2p_l59_1390630493_174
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
                                                                            local_t2p_l63_db453540ac_205 = value_205
                                                                            _roots.scopes[-1].append(local_t2p_l63_db453540ac_205)
                                                                        with _roots.heap.statement_context:
                                                                            value_207 = local_t2p_l63_db453540ac_205
                                                                            value_208 = _Cell(value_207)
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = "getOwnPropertyDescriptor"
                                                                            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_208, value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            local_t2p_l64_adcd6ff785_212 = value_212
                                                                            _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_212)
                                                                        with _roots.heap.statement_context:
                                                                            value_214 = local_t2p_l63_db453540ac_205
                                                                            value_215 = _Cell(value_214)
                                                                            _stmt_stack[-1].append(value_215)
                                                                            value_216 = local_t2p_l64_adcd6ff785_212
                                                                            value_217 = _Cell(value_216)
                                                                            _stmt_stack[-1].append(value_217)
                                                                            value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_215, value_217)
                                                                            _stmt_stack[-1].append(value_218)
                                                                            local_t2p_l65_f9c133897b_218 = value_218
                                                                            _roots.scopes[-1].append(local_t2p_l65_f9c133897b_218)
                                                                        value_220 = local_t2p_l65_f9c133897b_218
                                                                        value_221 = _Cell(value_220)
                                                                        _stmt_stack[-1].append(value_221)
                                                                        value_222 = local_t2p_l63_db453540ac_205
                                                                        value_223 = _Cell(value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = local_t2p_l64_adcd6ff785_212
                                                                        value_225 = _Cell(value_224)
                                                                        _stmt_stack[-1].append(value_225)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_226 = local_t2p_l37_91a9f6584d_4.get()
                                                                                value_227 = _Cell(value_226)
                                                                                value_228 = local_t2p_l59_1390630493_174
                                                                                value_229 = _Cell(value_228)
                                                                                value_230 = _Vector([value_227, value_229], 2)
                                                                                local_t2p_l66_5e235f308e_230 = _roots.bind(_Cell(value_230))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_232 = _roots.keep(local_t2p_l66_5e235f308e_230)
                                                                            value_233 = value_232
                                                                        value_234 = _Cell(value_233)
                                                                        _stmt_stack[-1].append(value_234)
                                                                        value_235 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_221, value_223, value_225, value_234)
                                                                        _stmt_stack[-1].append(value_235)
                                                                        value_236 = value_235
                                                                    value_237 = _Cell(value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    value_238 = _roots.keep(_Vector([value_200, value_202, value_237], 3))
                                                                    local_t2p_l67_c324e1f797_238 = _roots.bind(_Cell(value_238))
                                                                value_240 = _roots.keep(local_t2p_l67_c324e1f797_238)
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
                                                nonlocal local_t2p_l58_6c79e4146d_162
                                                _stmt_stack.append([])
                                                try:
                                                    value_246 = local_t2p_l57_b6d032597d_157.get()
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = local_t2p_l58_6c79e4146d_162
                                                    value_249 = value_248 + 1.0
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_247, value_250)
                                                    local_t2p_l58_6c79e4146d_162 = value_251
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l68_7c1e8a52bd_251 = _roots.bind(_Cell(value_165.value))
                                        with _roots.heap.statement_context:
                                            value_253 = None
                                            try:
                                                try:
                                                    def value_255():
                                                        nonlocal local_t2p_l58_6c79e4146d_162
                                                        with _roots.heap.statement_context:
                                                            value_256 = local_t2p_l57_b6d032597d_157.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_257)
                                                    value_255()
                                                except _Thrown as value_254:
                                                    if value_254.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l69_b7c6e616fa_258 = _roots.bind(_Cell(value_254.value))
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
                                            value_260 = local_t2p_l68_7c1e8a52bd_251.get()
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
                                        value_261 = local_t2p_l57_b6d032597d_157.get()
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = _Cell(value_261)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_262)
                                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l109_9cb708f1bd_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l109_9cb708f1bd_3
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74, unit_5f1acd6a945c, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74 = True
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
                        return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697(state)
                    def clone():
                        return value_3()
                    return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697(state)
                    def clone():
                        return value_10()
                    return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l111_90fcc95819_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l111_90fcc95819_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a, unit_c5fed1039dd5, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l125_dfc203f750_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l126_a538c967b7_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l127_ca7e0756c7_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l127_ca7e0756c7_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e = True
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
                value_11 = local_t2p_l283_a60f7df81f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27(state, local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, local_t2p_l464_06b95a23fa_2, local_t2p_l465_674f3ec0aa_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_ea9546d6fc02, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27 = True
    with state._heap.frame(state, (local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, local_t2p_l464_06b95a23fa_2, local_t2p_l465_674f3ec0aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l465_674f3ec0aa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l466_b2a921a891_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l466_b2a921a891_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l466_b2a921a891_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "values"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l467_77efe3b9a4_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l467_77efe3b9a4_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l466_b2a921a891_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l467_77efe3b9a4_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l468_2160f67ed6_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l468_2160f67ed6_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l468_2160f67ed6_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l466_b2a921a891_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l467_77efe3b9a4_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l465_674f3ec0aa_3.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("diff_3242")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l469_aa49a37ac2_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l469_aa49a37ac2_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l465_674f3ec0aa_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l462_8dbc4a143e_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l463_04970c883d_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l464_06b95a23fa_2.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture2.get()
                        value_59 = _Cell(value_58)
                        return value_52(value_55, value_57, value_59)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6), (state, capture0, capture1, capture2,))
                value_60 = _roots.keep(value_52(value_47, value_49, value_51))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_61)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda(state, local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1, local_t2p_l549_ee579b0f4e_2, local_t2p_l550_f2642d36b1_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda, unit_a28d0c353178, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda = True
    with state._heap.frame(state, (local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1, local_t2p_l549_ee579b0f4e_2, local_t2p_l550_f2642d36b1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l550_f2642d36b1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l547_9596fa1b52_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l548_ea772ff224_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l549_ee579b0f4e_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5 = True
    with state._heap.frame(state, (local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l653_07b27e793e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("delim_3468")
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
                value_11 = local_t2p_l653_07b27e793e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l650_18d74559bc_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l651_34cfb1359f_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l652_5894f26a25_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8, unit_1ff4e8910549, unit_3d0c4d3b503e, unit_a28d0c353178, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8 = True
    with state._heap.frame(state, (local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l669_b5eb9cb06d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:3359:4055:forIn")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l669_b5eb9cb06d_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l666_e16dd55cc3_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l667_78a377b956_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l668_105b601752_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        def value_19(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_20 = capture0.get()
                                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                                value_22 = _Cell(value_21)
                                value_23 = capture1.get()
                                value_24 = _Cell(value_23)
                                value_25 = capture2.get()
                                value_26 = _Cell(value_25)
                                return value_19(value_22, value_24, value_26)
                            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02), (state, capture0, capture1, capture2,))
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l669_b5eb9cb06d_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l666_e16dd55cc3_0.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l667_78a377b956_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l668_105b601752_2.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                                value_41 = _Cell(value_40)
                                value_42 = capture1.get()
                                value_43 = _Cell(value_42)
                                value_44 = capture2.get()
                                value_45 = _Cell(value_44)
                                return value_38(value_41, value_43, value_45)
                            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee), (state, capture0, capture1, capture2,))
                        value_46 = _roots.keep(value_38(value_33, value_35, value_37))
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_47)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a(state, local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a, unit_a28d0c353178, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a = True
    with state._heap.frame(state, (local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l694_4663863b8a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("diff_3242")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l694_4663863b8a_3.get()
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
                value_13 = local_t2p_l694_4663863b8a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l691_23161ab220_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l692_134db50d7d_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l693_291882e2f9_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6(state, local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l787_046bc2e8f1_2, local_t2p_l788_cc7389185a_3, local_t2p_l789_b9b5eeef75_4, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b9779561961f, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6 = True
    with state._heap.frame(state, (local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l787_046bc2e8f1_2, local_t2p_l788_cc7389185a_3, local_t2p_l789_b9b5eeef75_4, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("activeIsolate")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l793_344a959441_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l793_344a959441_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("vendor_loader_src_config_isolate_ts:343")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("normalizeRecord")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_21()
                    return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_15, value_16, value_17, value_18, value_19, value_20, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l790_c854a6275b_5.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("options")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("isolate")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_35], 1))
                        local_t2p_l794_27b0d47a26_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l794_27b0d47a26_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("normalizeRecord")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_40, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_44)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_46 = _Cell("Object")
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(True)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l795_04ea3e215e_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l795_04ea3e215e_48)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l795_04ea3e215e_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = "entries"
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                                _stmt_stack[-1].append(value_55)
                                local_t2p_l796_5bc983b448_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l796_5bc983b448_55)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l795_04ea3e215e_48
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l796_5bc983b448_55
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l797_4bfa0013d6_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l797_4bfa0013d6_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = local_t2p_l797_4bfa0013d6_61
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l795_04ea3e215e_48
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l796_5bc983b448_55
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_69 = _Cell("vendor_loader_src_config_isolate_ts:343")
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell("normalizeRecord")
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("")
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell(True)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(True)
                                            _stmt_stack[-1].append(value_74)
                                            def value_75():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_75()
                                                return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
                                            value_76 = _roots.keep(value_75())
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_69, value_70, value_71, value_72, value_73, value_74, value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            def value_82():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l791_77a3dcc44d_6.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _Cell("isolate")
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = _Cell(value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _roots.keep(_Vector([value_87], 1))
                                                        local_t2p_l798_4cfe301086_88 = _roots.bind(_Cell(value_88))
                                                    value_90 = _roots.keep(local_t2p_l798_4cfe301086_88)
                                                    value_91 = value_90
                                                return value_91
                                            value_92 = _roots.keep(value_82())
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = _Cell("normalizeRecord")
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(True)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_79, value_81, value_93, value_94, value_95)
                                            _stmt_stack[-1].append(value_96)
                                            local_t2p_l799_63244c57b8_96 = value_96
                                            _roots.scopes[-1].append(local_t2p_l799_63244c57b8_96)
                                        value_98 = local_t2p_l799_63244c57b8_96
                                        value_99 = value_98.tag
                                        value_100 = value_99 == 0
                                        value_101 = value_100
                                        if not value_100:
                                            value_102 = local_t2p_l799_63244c57b8_96
                                            value_103 = value_102.tag
                                            value_104 = value_103 == 1
                                            value_101 = value_104
                                        if value_101:
                                            def value_106():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_107)
                                                        local_t2p_l800_01416cdfca_107 = value_107
                                                        _roots.scopes[-1].append(local_t2p_l800_01416cdfca_107)
                                                    value_109 = local_t2p_l800_01416cdfca_107
                                                    value_110 = value_109
                                                return value_110
                                            value_111 = _roots.keep(value_106())
                                            value_105 = value_111
                                        else:
                                            value_112 = local_t2p_l799_63244c57b8_96
                                            value_105 = value_112
                                        value_113 = _roots.keep(value_105)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _roots.keep(_Vector([value_114], 1))
                                    local_t2p_l801_04995216b3_115 = _roots.bind(_Cell(value_115))
                                value_117 = _roots.keep(local_t2p_l801_04995216b3_115)
                                value_118 = value_117
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = value_120
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l802_ff0ab0d4d6_123 = _roots.bind(_Cell(value_123))
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l802_ff0ab0d4d6_123.get()
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(0.0)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_126, value_127)
                        local_t2p_l803_d977491218_128 = value_128
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_130 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_132 = local_t2p_l803_d977491218_128
                                            value_133 = value_132 >= 0.0
                                            value_134 = value_133
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_134:
                                            break
                                        try:
                                            def value_135():
                                                nonlocal local_t2p_l803_d977491218_128
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_136 = local_t2p_l802_ff0ab0d4d6_123.get()
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell(value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = local_t2p_l803_d977491218_128
                                                        value_139 = _Cell(value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_137, value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        local_t2p_l804_35ac0914a3_142 = _roots.bind(_Cell(value_142))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l805_7b21692dbc_143 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_145 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_147 = local_t2p_l804_35ac0914a3_142.get()
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = _Cell(value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_148, value_149)
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = _Cell(value_150)
                                                                            _stmt_stack[-1].append(value_151)
                                                                            value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_151)
                                                                            local_t2p_l805_7b21692dbc_143.value = value_152
                                                                    except _Thrown as value_146:
                                                                        if value_146.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l806_16615175a1_152 = _roots.bind(_Cell(value_146.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_154 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_156():
                                                                                                nonlocal local_t2p_l803_d977491218_128
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_157 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_159 = local_t2p_l804_35ac0914a3_142.get()
                                                                                                                _stmt_stack[-1].append(value_159)
                                                                                                                value_160 = _Cell(value_159)
                                                                                                                _stmt_stack[-1].append(value_160)
                                                                                                                value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_160)
                                                                                                        except _Thrown as value_158:
                                                                                                            if value_158.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l807_11a7516021_161 = _roots.bind(_Cell(value_158.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_158:
                                                                                                        value_157 = value_158
                                                                                                    if not isinstance(value_157, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_157):
                                                                                                                pass
                                                                                                        except BaseException as value_158:
                                                                                                            value_157 = value_158
                                                                                                    if value_157 is not None:
                                                                                                        raise value_157
                                                                                            value_156()
                                                                                        except _Thrown as value_155:
                                                                                            if value_155.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l808_fcfd6368a8_162 = _roots.bind(_Cell(value_155.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_155:
                                                                                        value_154 = value_155
                                                                                    if not isinstance(value_154, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_154):
                                                                                                pass
                                                                                        except BaseException as value_155:
                                                                                            value_154 = value_155
                                                                                    if value_154 is not None:
                                                                                        raise value_154
                                                                                with _roots.heap.statement_context:
                                                                                    value_164 = local_t2p_l806_16615175a1_152.get()
                                                                                    _stmt_stack[-1].append(value_164)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_164, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_146:
                                                                    value_145 = value_146
                                                                if not isinstance(value_145, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_145):
                                                                            pass
                                                                    except BaseException as value_146:
                                                                        value_145 = value_146
                                                                if value_145 is not None:
                                                                    raise value_145
                                                            value_165 = local_t2p_l805_7b21692dbc_143.get()
                                                            value_166 = _roots.keep(value_165)
                                                        local_t2p_l809_89e6ac0d34_166 = value_166
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l810_81e3dd0f30_167 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_169 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_171 = local_t2p_l804_35ac0914a3_142.get()
                                                                            _stmt_stack[-1].append(value_171)
                                                                            value_172 = _Cell(value_171)
                                                                            _stmt_stack[-1].append(value_172)
                                                                            value_173 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_173)
                                                                            value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_172, value_173)
                                                                            _stmt_stack[-1].append(value_174)
                                                                            local_t2p_l810_81e3dd0f30_167.value = value_174
                                                                    except _Thrown as value_170:
                                                                        if value_170.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l811_dbc73851c1_174 = _roots.bind(_Cell(value_170.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_176 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_178():
                                                                                                nonlocal local_t2p_l803_d977491218_128, local_t2p_l809_89e6ac0d34_166
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_179 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_181 = local_t2p_l804_35ac0914a3_142.get()
                                                                                                                _stmt_stack[-1].append(value_181)
                                                                                                                value_182 = _Cell(value_181)
                                                                                                                _stmt_stack[-1].append(value_182)
                                                                                                                value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_182)
                                                                                                        except _Thrown as value_180:
                                                                                                            if value_180.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l812_8be75d12a9_183 = _roots.bind(_Cell(value_180.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_180:
                                                                                                        value_179 = value_180
                                                                                                    if not isinstance(value_179, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_179):
                                                                                                                pass
                                                                                                        except BaseException as value_180:
                                                                                                            value_179 = value_180
                                                                                                    if value_179 is not None:
                                                                                                        raise value_179
                                                                                            value_178()
                                                                                        except _Thrown as value_177:
                                                                                            if value_177.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l813_c80be2be52_184 = _roots.bind(_Cell(value_177.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_177:
                                                                                        value_176 = value_177
                                                                                    if not isinstance(value_176, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_176):
                                                                                                pass
                                                                                        except BaseException as value_177:
                                                                                            value_176 = value_177
                                                                                    if value_176 is not None:
                                                                                        raise value_176
                                                                                with _roots.heap.statement_context:
                                                                                    value_186 = local_t2p_l811_dbc73851c1_174.get()
                                                                                    _stmt_stack[-1].append(value_186)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_186, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_170:
                                                                    value_169 = value_170
                                                                if not isinstance(value_169, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_169):
                                                                            pass
                                                                    except BaseException as value_170:
                                                                        value_169 = value_170
                                                                if value_169 is not None:
                                                                    raise value_169
                                                            value_187 = local_t2p_l810_81e3dd0f30_167.get()
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = value_187
                                                        local_t2p_l814_96e50a172b_188 = value_188
                                                        _roots.scopes[-1].append(local_t2p_l814_96e50a172b_188)
                                                    with _roots.heap.statement_context:
                                                        value_190 = local_t2p_l804_35ac0914a3_142.get()
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = _Cell(value_190)
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_191, value_192)
                                                    with _roots.heap.statement_context:
                                                        value_194 = _Cell("realm")
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = _Cell(False)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_194, value_195)
                                                        _stmt_stack[-1].append(value_196)
                                                        local_t2p_l815_2b5c5f8886_196 = value_196
                                                        _roots.scopes[-1].append(local_t2p_l815_2b5c5f8886_196)
                                                    with _roots.heap.statement_context:
                                                        value_198 = local_t2p_l814_96e50a172b_188
                                                        value_199 = _Cell(value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = True
                                                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = _Cell(value_201)
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_199, value_202)
                                                        value_204 = value_203
                                                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = _Cell(value_205)
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_206)
                                                        if value_207:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_208 = local_t2p_l792_e80decd9ae_7.get()
                                                                local_t2p_l816_7a38bb7514_208 = value_208
                                                                _roots.scopes[-1].append(local_t2p_l816_7a38bb7514_208)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_210 = local_t2p_l816_7a38bb7514_208
                                                            value_211 = _Cell(value_210)
                                                            _stmt_stack[-1].append(value_211)
                                                            value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                                                            if value_212:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_214 = local_t2p_l793_344a959441_11.get()
                                                                        _stmt_stack[-1].append(value_214)
                                                                        value_215 = _Cell(value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                                                                        _stmt_stack[-1].append(value_216)
                                                                        local_t2p_l817_3c945fe32a_216 = value_216
                                                                        _roots.scopes[-1].append(local_t2p_l817_3c945fe32a_216)
                                                                    value_218 = local_t2p_l817_3c945fe32a_216
                                                                    value_219 = value_218.tag
                                                                    value_220 = value_219 == 0
                                                                    value_221 = value_220
                                                                    if not value_220:
                                                                        value_222 = local_t2p_l817_3c945fe32a_216
                                                                        value_223 = value_222.tag
                                                                        value_224 = value_223 == 1
                                                                        value_221 = value_224
                                                                    if value_221:
                                                                        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_226)
                                                                        value_225 = value_226
                                                                    else:
                                                                        value_227 = local_t2p_l817_3c945fe32a_216
                                                                        value_228 = _Cell(value_227)
                                                                        _stmt_stack[-1].append(value_228)
                                                                        value_229 = local_t2p_l809_89e6ac0d34_166
                                                                        value_230 = value_229
                                                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                                                                        _stmt_stack[-1].append(value_231)
                                                                        value_232 = _Cell(value_231)
                                                                        _stmt_stack[-1].append(value_232)
                                                                        value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_228, value_232)
                                                                        _stmt_stack[-1].append(value_233)
                                                                        value_225 = value_233
                                                                    value_234 = _roots.keep(value_225)
                                                                value_235 = _Cell(value_234)
                                                                _stmt_stack[-1].append(value_235)
                                                                value_236 = local_t2p_l814_96e50a172b_188
                                                                value_237 = _Cell(value_236)
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_235, value_237)
                                                                value_239 = value_238
                                                                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_239,))
                                                                _stmt_stack[-1].append(value_240)
                                                                value_213 = value_240
                                                            else:
                                                                value_241 = local_t2p_l816_7a38bb7514_208
                                                                value_213 = value_241
                                                            value_242 = _roots.keep(value_213)
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                                                        if value_244:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_245 = local_t2p_l815_2b5c5f8886_196
                                                        value_246 = _Cell(value_245)
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = local_t2p_l786_6ad99cade3_1.get()
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = _Cell(value_247)
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = _Cell(value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = local_t2p_l814_96e50a172b_188
                                                        value_252 = _Cell(value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_250, value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = _Cell(value_253)
                                                        _stmt_stack[-1].append(value_254)
                                                        value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_246, value_254)
                                                    with _roots.heap.statement_context:
                                                        value_256 = local_t2p_l815_2b5c5f8886_196
                                                        value_257 = _Cell(value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                                        _stmt_stack[-1].append(value_258)
                                                        value_259 = _Cell(value_258)
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_259)
                                                        value_261 = not (value_260)
                                                        value_262 = value_261
                                                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_262,))
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = _Cell(value_263)
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_264)
                                                        if value_265:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_266 = local_t2p_l785_e1d90031cb_0.get()
                                                                        _stmt_stack[-1].append(value_266)
                                                                        value_267 = _Cell(value_266)
                                                                        _stmt_stack[-1].append(value_267)
                                                                        value_268 = _Cell("loader")
                                                                        _stmt_stack[-1].append(value_268)
                                                                        value_269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_267, value_268)
                                                                        _stmt_stack[-1].append(value_269)
                                                                        local_t2p_l818_9c61db4393_269 = value_269
                                                                        _roots.scopes[-1].append(local_t2p_l818_9c61db4393_269)
                                                                    with _roots.heap.statement_context:
                                                                        value_271 = local_t2p_l818_9c61db4393_269
                                                                        value_272 = _Cell(value_271)
                                                                        _stmt_stack[-1].append(value_272)
                                                                        value_273 = "entries"
                                                                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = _Cell(value_274)
                                                                        _stmt_stack[-1].append(value_275)
                                                                        value_276 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_272, value_275)
                                                                        _stmt_stack[-1].append(value_276)
                                                                        local_t2p_l819_ac1b72ef0e_276 = value_276
                                                                        _roots.scopes[-1].append(local_t2p_l819_ac1b72ef0e_276)
                                                                    with _roots.heap.statement_context:
                                                                        value_278 = local_t2p_l818_9c61db4393_269
                                                                        value_279 = _Cell(value_278)
                                                                        _stmt_stack[-1].append(value_279)
                                                                        value_280 = local_t2p_l819_ac1b72ef0e_276
                                                                        value_281 = _Cell(value_280)
                                                                        _stmt_stack[-1].append(value_281)
                                                                        value_282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_279, value_281)
                                                                        _stmt_stack[-1].append(value_282)
                                                                        local_t2p_l820_155c17c366_282 = value_282
                                                                        _roots.scopes[-1].append(local_t2p_l820_155c17c366_282)
                                                                    value_284 = local_t2p_l820_155c17c366_282
                                                                    value_285 = _Cell(value_284)
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = local_t2p_l818_9c61db4393_269
                                                                    value_287 = _Cell(value_286)
                                                                    _stmt_stack[-1].append(value_287)
                                                                    value_288 = local_t2p_l819_ac1b72ef0e_276
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_290 = _Vector([], 0)
                                                                            local_t2p_l821_1fd1a58e33_290 = _roots.bind(_Cell(value_290))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_292 = _roots.keep(local_t2p_l821_1fd1a58e33_290)
                                                                        value_293 = value_292
                                                                    value_294 = _Cell(value_293)
                                                                    _stmt_stack[-1].append(value_294)
                                                                    value_295 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_285, value_287, value_289, value_294)
                                                                    _stmt_stack[-1].append(value_295)
                                                                    value_296 = value_295
                                                                value_297 = _Cell(value_296)
                                                                _stmt_stack[-1].append(value_297)
                                                                value_298 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                local_t2p_l822_2e65f76d5d_298 = _roots.bind(_Cell(value_298))
                                                            with _roots.heap.statement_context:
                                                                value_300 = local_t2p_l822_2e65f76d5d_298.get()
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = _Cell(value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                value_302 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_302)
                                                                value_303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_301, value_302)
                                                                local_t2p_l823_f61a35aebc_303 = value_303
                                                            with _roots.heap.statement_context:
                                                                value_305 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_307 = local_t2p_l823_f61a35aebc_303
                                                                                    value_308 = value_307 >= 0.0
                                                                                    value_309 = value_308
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_309:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_310 = local_t2p_l822_2e65f76d5d_298.get()
                                                                                            _stmt_stack[-1].append(value_310)
                                                                                            value_311 = _Cell(value_310)
                                                                                            _stmt_stack[-1].append(value_311)
                                                                                            value_312 = local_t2p_l823_f61a35aebc_303
                                                                                            value_313 = _Cell(value_312)
                                                                                            _stmt_stack[-1].append(value_313)
                                                                                            value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_311, value_313)
                                                                                            _stmt_stack[-1].append(value_314)
                                                                                            local_t2p_l824_24222d541b_314 = _roots.bind(_Cell(value_314))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_316():
                                                                                                nonlocal local_t2p_l803_d977491218_128, local_t2p_l809_89e6ac0d34_166, local_t2p_l823_f61a35aebc_303
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_317 = _Cell("vendor_loader_src_config_isolate_ts:343")
                                                                                                        _stmt_stack[-1].append(value_317)
                                                                                                        value_318 = _Cell("normalizeRecord")
                                                                                                        _stmt_stack[-1].append(value_318)
                                                                                                        value_319 = _Cell(1.0)
                                                                                                        _stmt_stack[-1].append(value_319)
                                                                                                        value_320 = _Cell("")
                                                                                                        _stmt_stack[-1].append(value_320)
                                                                                                        value_321 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_321)
                                                                                                        value_322 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_322)
                                                                                                        def value_323():
                                                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                                                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                                            def clone():
                                                                                                                return value_323()
                                                                                                            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
                                                                                                        value_324 = _roots.keep(value_323())
                                                                                                        value_325 = _Cell(value_324)
                                                                                                        _stmt_stack[-1].append(value_325)
                                                                                                        value_326 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_317, value_318, value_319, value_320, value_321, value_322, value_325)
                                                                                                        _stmt_stack[-1].append(value_326)
                                                                                                        value_327 = _Cell(value_326)
                                                                                                        _stmt_stack[-1].append(value_327)
                                                                                                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_328)
                                                                                                        value_329 = _Cell(value_328)
                                                                                                        _stmt_stack[-1].append(value_329)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_330 = local_t2p_l824_24222d541b_314.get()
                                                                                                                _stmt_stack[-1].append(value_330)
                                                                                                                value_331 = _Cell(value_330)
                                                                                                                _stmt_stack[-1].append(value_331)
                                                                                                                value_332 = _Cell("options")
                                                                                                                _stmt_stack[-1].append(value_332)
                                                                                                                value_333 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_331, value_332)
                                                                                                                _stmt_stack[-1].append(value_333)
                                                                                                                value_334 = _Cell(value_333)
                                                                                                                _stmt_stack[-1].append(value_334)
                                                                                                                value_335 = _Cell("isolate")
                                                                                                                _stmt_stack[-1].append(value_335)
                                                                                                                value_336 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_334, value_335)
                                                                                                                _stmt_stack[-1].append(value_336)
                                                                                                                value_337 = _Cell(value_336)
                                                                                                                _stmt_stack[-1].append(value_337)
                                                                                                                value_338 = _roots.keep(_Vector([value_337], 1))
                                                                                                                local_t2p_l825_ee2860b1a6_338 = _roots.bind(_Cell(value_338))
                                                                                                            value_340 = _roots.keep(local_t2p_l825_ee2860b1a6_338)
                                                                                                            value_341 = value_340
                                                                                                        value_342 = _Cell(value_341)
                                                                                                        _stmt_stack[-1].append(value_342)
                                                                                                        value_343 = _Cell("normalizeRecord")
                                                                                                        _stmt_stack[-1].append(value_343)
                                                                                                        value_344 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_344)
                                                                                                        value_345 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_327, value_329, value_342, value_343, value_344)
                                                                                                        _stmt_stack[-1].append(value_345)
                                                                                                        local_t2p_l826_eb84f48600_345 = value_345
                                                                                                        _roots.scopes[-1].append(local_t2p_l826_eb84f48600_345)
                                                                                                    value_347 = local_t2p_l826_eb84f48600_345
                                                                                                    value_348 = value_347.tag
                                                                                                    value_349 = value_348 == 0
                                                                                                    value_350 = value_349
                                                                                                    if not value_349:
                                                                                                        value_351 = local_t2p_l826_eb84f48600_345
                                                                                                        value_352 = value_351.tag
                                                                                                        value_353 = value_352 == 1
                                                                                                        value_350 = value_353
                                                                                                    if value_350:
                                                                                                        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_355)
                                                                                                        value_354 = value_355
                                                                                                    else:
                                                                                                        value_356 = local_t2p_l826_eb84f48600_345
                                                                                                        value_357 = _Cell(value_356)
                                                                                                        _stmt_stack[-1].append(value_357)
                                                                                                        value_358 = local_t2p_l809_89e6ac0d34_166
                                                                                                        value_359 = value_358
                                                                                                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                                                                                                        _stmt_stack[-1].append(value_360)
                                                                                                        value_361 = _Cell(value_360)
                                                                                                        _stmt_stack[-1].append(value_361)
                                                                                                        value_362 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_357, value_361)
                                                                                                        _stmt_stack[-1].append(value_362)
                                                                                                        value_354 = value_362
                                                                                                    value_363 = _roots.keep(value_354)
                                                                                                return value_363
                                                                                            value_364 = _roots.keep(value_316())
                                                                                            value_365 = _Cell(value_364)
                                                                                            _stmt_stack[-1].append(value_365)
                                                                                            value_366 = local_t2p_l815_2b5c5f8886_196
                                                                                            value_367 = _Cell(value_366)
                                                                                            _stmt_stack[-1].append(value_367)
                                                                                            value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367)
                                                                                            _stmt_stack[-1].append(value_368)
                                                                                            value_369 = _Cell(value_368)
                                                                                            _stmt_stack[-1].append(value_369)
                                                                                            value_370 = _Cell("label")
                                                                                            _stmt_stack[-1].append(value_370)
                                                                                            value_371 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_369, value_370)
                                                                                            _stmt_stack[-1].append(value_371)
                                                                                            value_372 = _Cell(value_371)
                                                                                            _stmt_stack[-1].append(value_372)
                                                                                            value_373 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_365, value_372)
                                                                                            value_374 = value_373
                                                                                            value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_374,))
                                                                                            _stmt_stack[-1].append(value_375)
                                                                                            value_376 = _Cell(value_375)
                                                                                            _stmt_stack[-1].append(value_376)
                                                                                            value_377 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_376)
                                                                                            if value_377:
                                                                                                def value_378():
                                                                                                    nonlocal local_t2p_l803_d977491218_128, local_t2p_l809_89e6ac0d34_166, local_t2p_l823_f61a35aebc_303
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_379)
                                                                                                        raise _Return(value_379)
                                                                                                value_378()
                                                                                            else:
                                                                                                pass
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_380 = local_t2p_l822_2e65f76d5d_298.get()
                                                                                        _stmt_stack[-1].append(value_380)
                                                                                        value_381 = _Cell(value_380)
                                                                                        _stmt_stack[-1].append(value_381)
                                                                                        value_382 = local_t2p_l823_f61a35aebc_303
                                                                                        value_383 = value_382 + 1.0
                                                                                        value_384 = _Cell(value_383)
                                                                                        _stmt_stack[-1].append(value_384)
                                                                                        value_385 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_381, value_384)
                                                                                        local_t2p_l823_f61a35aebc_303 = value_385
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_306:
                                                                        if value_306.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l827_cb9fe9de61_385 = _roots.bind(_Cell(value_306.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_387 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_389():
                                                                                                nonlocal local_t2p_l803_d977491218_128, local_t2p_l809_89e6ac0d34_166, local_t2p_l823_f61a35aebc_303
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_390 = local_t2p_l822_2e65f76d5d_298.get()
                                                                                                    _stmt_stack[-1].append(value_390)
                                                                                                    value_391 = _Cell(value_390)
                                                                                                    _stmt_stack[-1].append(value_391)
                                                                                                    value_392 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_391)
                                                                                            value_389()
                                                                                        except _Thrown as value_388:
                                                                                            if value_388.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l828_23cbb029ff_392 = _roots.bind(_Cell(value_388.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_388:
                                                                                        value_387 = value_388
                                                                                    if not isinstance(value_387, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_387):
                                                                                                pass
                                                                                        except BaseException as value_388:
                                                                                            value_387 = value_388
                                                                                    if value_387 is not None:
                                                                                        raise value_387
                                                                                with _roots.heap.statement_context:
                                                                                    value_394 = local_t2p_l827_cb9fe9de61_385.get()
                                                                                    _stmt_stack[-1].append(value_394)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_394, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_306:
                                                                    value_305 = value_306
                                                                if not isinstance(value_305, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_305):
                                                                            with _roots.heap.statement_context:
                                                                                value_395 = local_t2p_l822_2e65f76d5d_298.get()
                                                                                _stmt_stack[-1].append(value_395)
                                                                                value_396 = _Cell(value_395)
                                                                                _stmt_stack[-1].append(value_396)
                                                                                value_397 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_396)
                                                                    except BaseException as value_306:
                                                                        value_305 = value_306
                                                                if value_305 is not None:
                                                                    raise value_305
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_398 = local_t2p_l815_2b5c5f8886_196
                                                                value_399 = _Cell(value_398)
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399)
                                                                _stmt_stack[-1].append(value_400)
                                                                local_t2p_l829_99e41982d7_400 = value_400
                                                                _roots.scopes[-1].append(local_t2p_l829_99e41982d7_400)
                                                            with _roots.heap.statement_context:
                                                                value_402 = local_t2p_l829_99e41982d7_400
                                                                value_403 = _Cell(value_402)
                                                                _stmt_stack[-1].append(value_403)
                                                                value_404 = "delete"
                                                                value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                                                _stmt_stack[-1].append(value_405)
                                                                value_406 = _Cell(value_405)
                                                                _stmt_stack[-1].append(value_406)
                                                                value_407 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_403, value_406)
                                                                _stmt_stack[-1].append(value_407)
                                                                local_t2p_l830_503ec3ddf1_407 = value_407
                                                                _roots.scopes[-1].append(local_t2p_l830_503ec3ddf1_407)
                                                            with _roots.heap.statement_context:
                                                                value_409 = local_t2p_l829_99e41982d7_400
                                                                value_410 = _Cell(value_409)
                                                                _stmt_stack[-1].append(value_410)
                                                                value_411 = local_t2p_l830_503ec3ddf1_407
                                                                value_412 = _Cell(value_411)
                                                                _stmt_stack[-1].append(value_412)
                                                                value_413 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_410, value_412)
                                                                _stmt_stack[-1].append(value_413)
                                                                local_t2p_l831_ccd751c3fb_413 = value_413
                                                                _roots.scopes[-1].append(local_t2p_l831_ccd751c3fb_413)
                                                            value_415 = local_t2p_l831_ccd751c3fb_413
                                                            value_416 = _Cell(value_415)
                                                            _stmt_stack[-1].append(value_416)
                                                            value_417 = local_t2p_l829_99e41982d7_400
                                                            value_418 = _Cell(value_417)
                                                            _stmt_stack[-1].append(value_418)
                                                            value_419 = local_t2p_l830_503ec3ddf1_407
                                                            value_420 = _Cell(value_419)
                                                            _stmt_stack[-1].append(value_420)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_421 = local_t2p_l809_89e6ac0d34_166
                                                                    value_422 = value_421
                                                                    value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_422,))
                                                                    value_424 = _Cell(value_423)
                                                                    value_425 = _Vector([value_424], 1)
                                                                    local_t2p_l832_11000a4a39_425 = _roots.bind(_Cell(value_425))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_427 = _roots.keep(local_t2p_l832_11000a4a39_425)
                                                                value_428 = value_427
                                                            value_429 = _Cell(value_428)
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_416, value_418, value_420, value_429)
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = value_430
                                                    with _roots.heap.statement_context:
                                                        value_432 = local_t2p_l815_2b5c5f8886_196
                                                        value_433 = _Cell(value_432)
                                                        _stmt_stack[-1].append(value_433)
                                                        value_434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        value_435 = _Cell(value_434)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = _Cell("size")
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_435, value_436)
                                                        _stmt_stack[-1].append(value_437)
                                                        value_438 = _Cell(value_437)
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_438)
                                                        value_440 = not (value_439)
                                                        value_441 = value_440
                                                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_441,))
                                                        _stmt_stack[-1].append(value_442)
                                                        value_443 = _Cell(value_442)
                                                        _stmt_stack[-1].append(value_443)
                                                        value_444 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_443)
                                                        if value_444:
                                                            with _roots.heap.statement_context:
                                                                value_445 = local_t2p_l786_6ad99cade3_1.get()
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = _Cell(value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                value_447 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_446)
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = _Cell(value_447)
                                                                _stmt_stack[-1].append(value_448)
                                                                value_449 = local_t2p_l815_2b5c5f8886_196
                                                                value_450 = _Cell(value_449)
                                                                _stmt_stack[-1].append(value_450)
                                                                value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450)
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = _Cell(value_451)
                                                                _stmt_stack[-1].append(value_452)
                                                                value_453 = _Cell("label")
                                                                _stmt_stack[-1].append(value_453)
                                                                value_454 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_452, value_453)
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = _Cell(value_454)
                                                                _stmt_stack[-1].append(value_455)
                                                                value_456 = _Cell(True)
                                                                _stmt_stack[-1].append(value_456)
                                                                value_457 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_448, value_455, value_456)
                                                                value_458 = value_457
                                                                value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_458,))
                                                                _stmt_stack[-1].append(value_459)
                                                        else:
                                                            pass
                                            value_135()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_460():
                                                nonlocal local_t2p_l803_d977491218_128
                                                _stmt_stack.append([])
                                                try:
                                                    value_461 = local_t2p_l802_ff0ab0d4d6_123.get()
                                                    _stmt_stack[-1].append(value_461)
                                                    value_462 = _Cell(value_461)
                                                    _stmt_stack[-1].append(value_462)
                                                    value_463 = local_t2p_l803_d977491218_128
                                                    value_464 = value_463 + 1.0
                                                    value_465 = _Cell(value_464)
                                                    _stmt_stack[-1].append(value_465)
                                                    value_466 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_462, value_465)
                                                    local_t2p_l803_d977491218_128 = value_466
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_460()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_131:
                                if value_131.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l833_1647a4a6e9_466 = _roots.bind(_Cell(value_131.value))
                                        with _roots.heap.statement_context:
                                            value_468 = None
                                            try:
                                                try:
                                                    def value_470():
                                                        nonlocal local_t2p_l803_d977491218_128
                                                        with _roots.heap.statement_context:
                                                            value_471 = local_t2p_l802_ff0ab0d4d6_123.get()
                                                            _stmt_stack[-1].append(value_471)
                                                            value_472 = _Cell(value_471)
                                                            _stmt_stack[-1].append(value_472)
                                                            value_473 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_472)
                                                    value_470()
                                                except _Thrown as value_469:
                                                    if value_469.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l834_20f6b72b5c_473 = _roots.bind(_Cell(value_469.value))
                                                    else:
                                                        raise
                                            except BaseException as value_469:
                                                value_468 = value_469
                                            if not isinstance(value_468, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_468):
                                                        pass
                                                except BaseException as value_469:
                                                    value_468 = value_469
                                            if value_468 is not None:
                                                raise value_468
                                        _stmt_stack.append([])
                                        try:
                                            value_475 = local_t2p_l833_1647a4a6e9_466.get()
                                            _stmt_stack[-1].append(value_475)
                                            raise _Thrown("_exception_e18b50ad06c684", value_475, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_131:
                            value_130 = value_131
                        if not isinstance(value_130, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_130):
                                    _stmt_stack.append([])
                                    try:
                                        value_476 = local_t2p_l802_ff0ab0d4d6_123.get()
                                        _stmt_stack[-1].append(value_476)
                                        value_477 = _Cell(value_476)
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_477)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_131:
                                value_130 = value_131
                        if value_130 is not None:
                            raise value_130
            _stmt_stack.append([])
            try:
                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_479)
                raise _Return(value_479)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3(state, local_t2p_l841_64d3f155f0_0, local_t2p_l842_6642327029_1, local_t2p_l843_fa5e63dcb0_2, local_t2p_l844_629c53ca5e_3):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3, unit_acda9812ac6f, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3 = True
    with state._heap.frame(state, (local_t2p_l841_64d3f155f0_0, local_t2p_l842_6642327029_1, local_t2p_l843_fa5e63dcb0_2, local_t2p_l844_629c53ca5e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l842_6642327029_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l844_629c53ca5e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l841_64d3f155f0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l844_629c53ca5e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_isol_3e79769969(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590 = False
def fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590(state) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590"
    global _linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a(state)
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
