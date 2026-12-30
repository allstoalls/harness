# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4 = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4:
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72 = False
def fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b9f644c79035, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f04bce8feb40, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("thisArg")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l39_f5e4bdac94_7 = value_7
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = _Cell("name")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l40_8779ef86a9_11 = value_11
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = _Cell("filter")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l41_2e65edf862_15 = value_15
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("hooks")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l42_cf6373f4d7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l39_f5e4bdac94_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l38_1ba6fabe56_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = 0.0
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "object"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_33, value_36)
                        value_38 = value_37
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l43_afdf41e8b9_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l43_afdf41e8b9_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                    if value_43:
                        value_45 = local_t2p_l43_afdf41e8b9_39
                        value_44 = value_45
                    else:
                        value_46 = local_t2p_l38_1ba6fabe56_3.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = 0.0
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_52)
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "function"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_56, value_59)
                        value_61 = value_60
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_44 = value_62
                    value_63 = _roots.keep(value_44)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                if value_65:
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l38_1ba6fabe56_3.get()
                            local_t2p_l44_98e87f3811_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l44_98e87f3811_67)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l44_98e87f3811_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = "shift"
                            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                            _stmt_stack[-1].append(value_74)
                            local_t2p_l45_43479e4ff3_74 = value_74
                            _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_74)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_76 = local_t2p_l44_98e87f3811_67
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l45_43479e4ff3_74
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                            _stmt_stack[-1].append(value_80)
                            local_t2p_l46_1d7e83e9bb_80 = value_80
                            _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_80)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_82 = local_t2p_l46_1d7e83e9bb_80
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l44_98e87f3811_67
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l45_43479e4ff3_74
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        with _roots.heap.scope_context:
                            try:
                                value_88 = _Vector([], 0)
                                local_t2p_l47_e24738c294_88 = _roots.bind(_Cell(value_88))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_90 = _roots.keep(local_t2p_l47_e24738c294_88)
                            value_91 = value_90
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = value_93
                    value_66 = value_94
                else:
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_95)
                    value_66 = value_95
                value_96 = _Cell(value_66)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_96)
            except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l40_8779ef86a9_11
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    try:
                        value_100 = local_t2p_l38_1ba6fabe56_3.get()
                        local_t2p_l48_6e13c3f6c3_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_100)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l48_6e13c3f6c3_100
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = "shift"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_103, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l49_dfa465f779_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_107)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_109 = local_t2p_l48_6e13c3f6c3_100
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l49_dfa465f779_107
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_110, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l50_a93244f920_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_115 = local_t2p_l50_a93244f920_113
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = local_t2p_l48_6e13c3f6c3_100
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = local_t2p_l49_dfa465f779_107
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    with _roots.heap.scope_context:
                        try:
                            value_121 = _Vector([], 0)
                            local_t2p_l51_495981ac44_121 = _roots.bind(_Cell(value_121))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_123 = _roots.keep(local_t2p_l51_495981ac44_121)
                        value_124 = value_123
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_116, value_118, value_120, value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l40_8779ef86a9_11
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_133)
                                value_135 = value_134
                                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = "string"
                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_137, value_140)
                                value_142 = not (value_141)
                                value_143 = value_142
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                                _stmt_stack[-1].append(value_144)
                                local_t2p_l52_4223434bf1_144 = value_144
                                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_144)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_146 = local_t2p_l52_4223434bf1_144
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                            if value_148:
                                value_150 = local_t2p_l52_4223434bf1_144
                                value_149 = value_150
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_151 = local_t2p_l40_8779ef86a9_11
                                        value_152 = _Cell(value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                                        _stmt_stack[-1].append(value_153)
                                        local_t2p_l53_5fc9cb59f5_153 = value_153
                                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_153)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_155 = local_t2p_l53_5fc9cb59f5_153
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = "startsWith"
                                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_156, value_159)
                                        _stmt_stack[-1].append(value_160)
                                        local_t2p_l54_0591951947_160 = value_160
                                        _roots.scopes[-1].append(local_t2p_l54_0591951947_160)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_162 = local_t2p_l53_5fc9cb59f5_153
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = local_t2p_l54_0591951947_160
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_163, value_165)
                                        _stmt_stack[-1].append(value_166)
                                        local_t2p_l55_88de113ff7_166 = value_166
                                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_166)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_168 = local_t2p_l55_88de113ff7_166
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = local_t2p_l53_5fc9cb59f5_153
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = local_t2p_l54_0591951947_160
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_174 = "internal/"
                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                            value_176 = _Cell(value_175)
                                            value_177 = _Vector([value_176], 1)
                                            local_t2p_l56_3eec12e389_177 = _roots.bind(_Cell(value_177))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_179 = _roots.keep(local_t2p_l56_3eec12e389_177)
                                        value_180 = value_179
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_169, value_171, value_173, value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = value_182
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_184)
                                value_186 = not (value_185)
                                value_187 = value_186
                                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
                                _stmt_stack[-1].append(value_188)
                                value_149 = value_188
                            value_189 = _roots.keep(value_149)
                        local_t2p_l57_b6d032597d_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l57_b6d032597d_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_191 = local_t2p_l57_b6d032597d_189
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_192)
                    if value_193:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l36_817f2a98e4_1.get()
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell("_hooks")
                                _stmt_stack[-1].append(value_197)
                                value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_196, value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = "internal/dispatch"
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_199, value_202)
                                _stmt_stack[-1].append(value_203)
                                local_t2p_l58_6c79e4146d_203 = value_203
                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_203)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_205 = local_t2p_l58_6c79e4146d_203
                            value_206 = value_205.tag
                            value_207 = value_206 == 0
                            value_208 = value_207
                            if not value_207:
                                value_209 = local_t2p_l58_6c79e4146d_203
                                value_210 = value_209.tag
                                value_211 = value_210 == 1
                                value_208 = value_211
                            if value_208:
                                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_213)
                                value_212 = value_213
                            else:
                                value_214 = local_t2p_l58_6c79e4146d_203
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell("length")
                                _stmt_stack[-1].append(value_216)
                                value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_215, value_216)
                                _stmt_stack[-1].append(value_217)
                                value_212 = value_217
                            value_218 = _roots.keep(value_212)
                        value_194 = value_218
                    else:
                        value_219 = local_t2p_l57_b6d032597d_189
                        value_194 = value_219
                    value_220 = _roots.keep(value_194)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                if value_222:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_223 = local_t2p_l36_817f2a98e4_1.get()
                                local_t2p_l59_1390630493_223 = value_223
                                _roots.scopes[-1].append(local_t2p_l59_1390630493_223)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_225 = local_t2p_l59_1390630493_223
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = "emit"
                                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                                _stmt_stack[-1].append(value_230)
                                local_t2p_l60_9f8a8b22eb_230 = value_230
                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_230)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_232 = local_t2p_l59_1390630493_223
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = local_t2p_l60_9f8a8b22eb_230
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                                _stmt_stack[-1].append(value_236)
                                local_t2p_l61_2f58a2b6a6_236 = value_236
                                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_236)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = local_t2p_l61_2f58a2b6a6_236
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = local_t2p_l59_1390630493_223
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = local_t2p_l60_9f8a8b22eb_230
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = "internal/dispatch"
                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = local_t2p_l37_91a9f6584d_2.get()
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = local_t2p_l40_8779ef86a9_11
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = local_t2p_l38_1ba6fabe56_3.get()
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = local_t2p_l39_f5e4bdac94_7
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _roots.keep(_Vector([value_246, value_248, value_252, value_254, value_258], 5))
                                    local_t2p_l62_b3013a9588_259 = _roots.bind(_Cell(value_259))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_261 = _roots.keep(local_t2p_l62_b3013a9588_259)
                                value_262 = value_261
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = value_264
                    except (_Return, _Thrown) as _stmt_error:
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
                value_266 = local_t2p_l41_2e65edf862_15
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_268 = local_t2p_l39_f5e4bdac94_7
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                        _stmt_stack[-1].append(value_270)
                        local_t2p_l63_db453540ac_270 = value_270
                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_270)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_272 = local_t2p_l63_db453540ac_270
                    value_273 = value_272.tag
                    value_274 = value_273 == 0
                    value_275 = value_274
                    if not value_274:
                        value_276 = local_t2p_l63_db453540ac_270
                        value_277 = value_276.tag
                        value_278 = value_277 == 1
                        value_275 = value_278
                    if value_275:
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_280)
                        value_279 = value_280
                    else:
                        value_281 = local_t2p_l63_db453540ac_270
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell("Context")
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell("Context")
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_284, value_285, value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("filter")
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_288, value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_282, value_291)
                        _stmt_stack[-1].append(value_292)
                        value_279 = value_292
                    value_293 = _roots.keep(value_279)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_267, value_294)
            except (_Return, _Thrown) as _stmt_error:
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
                value_296 = local_t2p_l42_cf6373f4d7_19
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_298 = local_t2p_l36_817f2a98e4_1.get()
                                _stmt_stack[-1].append(value_298)
                                value_299 = _Cell(value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = _Cell("_hooks")
                                _stmt_stack[-1].append(value_300)
                                value_301 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_299, value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = local_t2p_l40_8779ef86a9_11
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_302, value_306)
                                _stmt_stack[-1].append(value_307)
                                local_t2p_l64_adcd6ff785_307 = value_307
                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_307)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_309 = local_t2p_l64_adcd6ff785_307
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_310)
                            if value_311:
                                value_313 = local_t2p_l64_adcd6ff785_307
                                value_312 = value_313
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_314 = _Vector([], 0)
                                        local_t2p_l65_f9c133897b_314 = _roots.bind(_Cell(value_314))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_316 = _roots.keep(local_t2p_l65_f9c133897b_314)
                                    value_317 = value_316
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_318)
                                _stmt_stack[-1].append(value_319)
                                value_312 = value_319
                            value_320 = _roots.keep(value_312)
                        local_t2p_l66_5e235f308e_320 = value_320
                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_320)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_322 = local_t2p_l66_5e235f308e_320
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = "filter"
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_323, value_326)
                        _stmt_stack[-1].append(value_327)
                        local_t2p_l67_c324e1f797_327 = value_327
                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_327)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_329 = local_t2p_l66_5e235f308e_320
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = local_t2p_l67_c324e1f797_327
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_330, value_332)
                        _stmt_stack[-1].append(value_333)
                        local_t2p_l68_7c1e8a52bd_333 = value_333
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_333)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_335 = local_t2p_l68_7c1e8a52bd_333
                    value_336 = _Cell(value_335)
                    _stmt_stack[-1].append(value_336)
                    value_337 = local_t2p_l66_5e235f308e_320
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l67_c324e1f797_327
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_341 = _Cell("")
                            _stmt_stack[-1].append(value_341)
                            value_342 = _Cell(1.0)
                            _stmt_stack[-1].append(value_342)
                            value_343 = _Cell("")
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(False)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell(True)
                            _stmt_stack[-1].append(value_345)
                            value_346 = local_t2p_l35_b2aa569bbd_0.get()
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = local_t2p_l39_f5e4bdac94_7
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l41_2e65edf862_15
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            def value_352(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_353 = capture0.get()
                                    value_354 = _Cell(value_353)
                                    value_355 = capture1.get()
                                    value_356 = _Cell(value_355)
                                    value_357 = capture2.get()
                                    value_358 = _Cell(value_357)
                                    return value_352(value_354, value_356, value_358)
                                return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304), (state, capture0, capture1, capture2,))
                            value_359 = _roots.keep(value_352(value_347, value_349, value_351))
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_341, value_342, value_343, value_344, value_345, value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = _Cell(value_361)
                            _stmt_stack[-1].append(value_362)
                            value_363 = _roots.keep(_Vector([value_362], 1))
                            local_t2p_l69_b7c6e616fa_363 = _roots.bind(_Cell(value_363))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_365 = _roots.keep(local_t2p_l69_b7c6e616fa_363)
                        value_366 = value_365
                    value_367 = _Cell(value_366)
                    _stmt_stack[-1].append(value_367)
                    value_368 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_336, value_338, value_340, value_367)
                    _stmt_stack[-1].append(value_368)
                    value_369 = value_368
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_297, value_370)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_372 = local_t2p_l39_f5e4bdac94_7
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = local_t2p_l42_cf6373f4d7_19
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = local_t2p_l40_8779ef86a9_11
                        value_381 = _Cell(value_380)
                        _stmt_stack[-1].append(value_381)
                        value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _roots.keep(_Vector([value_375, value_379, value_383], 3))
                        local_t2p_l70_df915044d4_384 = _roots.bind(_Cell(value_384))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_386 = _roots.keep(local_t2p_l70_df915044d4_384)
                    value_387 = value_386
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_388)
                _stmt_stack[-1].append(value_389)
                _roots.operands[0].append(value_389)
                return value_389
            except (_Return, _Thrown) as _stmt_error:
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
                value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_390)
                return value_390
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e = False
def fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e, unit_97e3fc1394c8, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e = True
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l150_e87f8ce08f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l154_d6377fcd0c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l152_3241db987f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l154_d6377fcd0c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111, unit_4d89f1d7a209, unit_835ed3e487d3, unit_98b689c1db8d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111 = True
    with state._heap.frame(state, (local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l175_9a4619eb6b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l175_9a4619eb6b_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("results_9580")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l176_e12fe5541c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l176_e12fe5541c_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "filter"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l177_6943ff4e80_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l176_e12fe5541c_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l177_6943ff4e80_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l178_3fae759af4_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l178_3fae759af4_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l178_3fae759af4_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l176_e12fe5541c_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l177_6943ff4e80_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = _Cell("")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(1.0)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l174_40543aba3e_0.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            def value_36(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_37 = capture0.get()
                                    value_38 = _Cell(value_37)
                                    return value_36(value_38)
                                return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef), (state, capture0,))
                            value_39 = _roots.keep(value_36(value_35))
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_29, value_30, value_31, value_32, value_33, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_42], 1))
                            local_t2p_l179_3f91bb9e57_43 = _roots.bind(_Cell(value_43))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l179_3f91bb9e57_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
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
                value_52 = local_t2p_l175_9a4619eb6b_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l174_40543aba3e_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0):
                    def invoke(argument1):
                        return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742(state, capture0, _Cell(argument1))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        return value_56(value_58)
                    return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5, unit_a28d0c353178, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5 = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l242_b6edf2537f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("hooks_9523")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l242_b6edf2537f_1.get()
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
                value_11 = local_t2p_l242_b6edf2537f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l241_ea025e53d8_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853, unit_98b689c1db8d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853 = True
    with state._heap.frame(state, (local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l375_d66d67585e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l375_d66d67585e_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l374_9ec5c4477e_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        def value_10(capture0):
                            def invoke(argument1):
                                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164(state, capture0, _Cell(argument1))
                            def clone():
                                value_11 = capture0.get()
                                value_12 = _Cell(value_11)
                                return value_10(value_12)
                            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164), (state, capture0,))
                        value_13 = _roots.keep(value_10(value_9))
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l375_d66d67585e_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l374_9ec5c4477e_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0):
                            def invoke(argument1):
                                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688(state, capture0, _Cell(argument1))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                return value_20(value_22)
                            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688), (state, capture0,))
                        value_23 = _roots.keep(value_20(value_19))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee(state, local_t2p_l388_6f31287587_0, local_t2p_l389_3da7494dc8_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee, unit_3d0c4d3b503e, unit_a28d0c353178, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee = True
    with state._heap.frame(state, (local_t2p_l388_6f31287587_0, local_t2p_l389_3da7494dc8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l389_3da7494dc8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l389_3da7494dc8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:11057:11073:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l389_3da7494dc8_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l388_6f31287587_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de(state, local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de, unit_232313f05355, unit_3d0c4d3b503e, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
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
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de = True
    with state._heap.frame(state, (local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("thisArg")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l416_80449e707c_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = _Cell("hooks")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l417_d86c330bbb_10 = value_10
                _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_10)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l414_2e85eb511f_1.get()
                        local_t2p_l418_86f5d81ddc_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l418_86f5d81ddc_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "_resolve"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l419_2e543eb58d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l418_86f5d81ddc_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l419_2e543eb58d_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l420_2323411c5e_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l420_2323411c5e_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l420_2323411c5e_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l418_86f5d81ddc_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l419_2e543eb58d_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = "bail"
                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l415_301f0c8f2d_2.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l421_8683cd7679_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l421_8683cd7679_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l422_e0d8907585_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l416_80449e707c_6.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l423_fc274b76e1_49 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_51 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l422_e0d8907585_46.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l423_fc274b76e1_49.value = value_56
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_52:
                                if value_52.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l424_7b20a309d4_56 = _roots.bind(_Cell(value_52.value))
                                        with _roots.heap.statement_context:
                                            value_58 = None
                                            try:
                                                try:
                                                    def value_60():
                                                        with _roots.heap.statement_context:
                                                            value_61 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_63 = local_t2p_l422_e0d8907585_46.get()
                                                                        _stmt_stack[-1].append(value_63)
                                                                        value_64 = _Cell(value_63)
                                                                        _stmt_stack[-1].append(value_64)
                                                                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_64)
                                                                except _Thrown as value_62:
                                                                    if value_62.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l425_ecf64a3b95_65 = _roots.bind(_Cell(value_62.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_62:
                                                                value_61 = value_62
                                                            if not isinstance(value_61, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_61):
                                                                        pass
                                                                except BaseException as value_62:
                                                                    value_61 = value_62
                                                            if value_61 is not None:
                                                                raise value_61
                                                    value_60()
                                                except _Thrown as value_59:
                                                    if value_59.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l426_7af04a8f4d_66 = _roots.bind(_Cell(value_59.value))
                                                    else:
                                                        raise
                                            except BaseException as value_59:
                                                value_58 = value_59
                                            if not isinstance(value_58, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_58):
                                                        pass
                                                except BaseException as value_59:
                                                    value_58 = value_59
                                            if value_58 is not None:
                                                raise value_58
                                        _stmt_stack.append([])
                                        try:
                                            value_68 = local_t2p_l424_7b20a309d4_56.get()
                                            _stmt_stack[-1].append(value_68)
                                            raise _Thrown("_exception_e18b50ad06c684", value_68, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_52:
                            value_51 = value_52
                        if not isinstance(value_51, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_51):
                                    pass
                            except BaseException as value_52:
                                value_51 = value_52
                        if value_51 is not None:
                            raise value_51
                    value_69 = local_t2p_l423_fc274b76e1_49.get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_71)
            with _roots.heap.statement_context:
                value_73 = local_t2p_l417_d86c330bbb_10
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l427_7597dba74e_74 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_76 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l422_e0d8907585_46.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_79, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l427_7597dba74e_74.value = value_81
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_77:
                                if value_77.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l428_bb839307d8_81 = _roots.bind(_Cell(value_77.value))
                                        with _roots.heap.statement_context:
                                            value_83 = None
                                            try:
                                                try:
                                                    def value_85():
                                                        with _roots.heap.statement_context:
                                                            value_86 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_88 = local_t2p_l422_e0d8907585_46.get()
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = _Cell(value_88)
                                                                        _stmt_stack[-1].append(value_89)
                                                                        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_89)
                                                                except _Thrown as value_87:
                                                                    if value_87.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l429_566fb868c4_90 = _roots.bind(_Cell(value_87.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_87:
                                                                value_86 = value_87
                                                            if not isinstance(value_86, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_86):
                                                                        pass
                                                                except BaseException as value_87:
                                                                    value_86 = value_87
                                                            if value_86 is not None:
                                                                raise value_86
                                                    value_85()
                                                except _Thrown as value_84:
                                                    if value_84.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l430_688a88d892_91 = _roots.bind(_Cell(value_84.value))
                                                    else:
                                                        raise
                                            except BaseException as value_84:
                                                value_83 = value_84
                                            if not isinstance(value_83, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_83):
                                                        pass
                                                except BaseException as value_84:
                                                    value_83 = value_84
                                            if value_83 is not None:
                                                raise value_83
                                        _stmt_stack.append([])
                                        try:
                                            value_93 = local_t2p_l428_bb839307d8_81.get()
                                            _stmt_stack[-1].append(value_93)
                                            raise _Thrown("_exception_e18b50ad06c684", value_93, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_77:
                            value_76 = value_77
                        if not isinstance(value_76, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_76):
                                    pass
                            except BaseException as value_77:
                                value_76 = value_77
                        if value_76 is not None:
                            raise value_76
                    value_94 = local_t2p_l427_7597dba74e_74.get()
                    _stmt_stack[-1].append(value_94)
                    value_95 = value_94
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_96)
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l422_e0d8907585_46.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(2.0)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_99, value_100)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_102 = local_t2p_l417_d86c330bbb_10
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l431_a3c7a6ae7b_106 = _roots.bind(_Cell(value_106))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = local_t2p_l431_a3c7a6ae7b_106.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(0.0)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_109, value_110)
                        local_t2p_l432_a407c87dff_111 = value_111
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_113 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_115 = local_t2p_l432_a407c87dff_111
                                            value_116 = value_115 >= 0.0
                                            value_117 = value_116
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_117:
                                            break
                                        try:
                                            def value_118():
                                                nonlocal local_t2p_l432_a407c87dff_111
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_119 = local_t2p_l431_a3c7a6ae7b_106.get()
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = local_t2p_l432_a407c87dff_111
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_120, value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        local_t2p_l433_9754cc4ce1_123 = value_123
                                                        _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_123)
                                                    with _roots.heap.statement_context:
                                                        value_125 = _Cell("result")
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell(False)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_125, value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        local_t2p_l434_82ee72bd7a_127 = value_127
                                                        _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_127)
                                                    with _roots.heap.statement_context:
                                                        value_129 = local_t2p_l433_9754cc4ce1_123
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = _Cell("removed")
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_133)
                                                        if value_134:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_135 = local_t2p_l434_82ee72bd7a_127
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_137 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = _Cell(True)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_137, value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                local_t2p_l435_db9aa165d2_139 = value_139
                                                                _roots.scopes[-1].append(local_t2p_l435_db9aa165d2_139)
                                                            with _roots.heap.statement_context:
                                                                value_141 = local_t2p_l435_db9aa165d2_139
                                                                value_142 = _Cell(value_141)
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = "apply"
                                                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = _Cell(value_144)
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_142, value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                local_t2p_l436_f9299e6a57_146 = value_146
                                                                _roots.scopes[-1].append(local_t2p_l436_f9299e6a57_146)
                                                            with _roots.heap.statement_context:
                                                                value_148 = local_t2p_l435_db9aa165d2_139
                                                                value_149 = _Cell(value_148)
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = local_t2p_l436_f9299e6a57_146
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_149, value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                local_t2p_l437_889804e607_152 = value_152
                                                                _roots.scopes[-1].append(local_t2p_l437_889804e607_152)
                                                            value_154 = local_t2p_l437_889804e607_152
                                                            value_155 = _Cell(value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = local_t2p_l435_db9aa165d2_139
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = local_t2p_l436_f9299e6a57_146
                                                            value_159 = _Cell(value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_160 = local_t2p_l433_9754cc4ce1_123
                                                                    value_161 = _Cell(value_160)
                                                                    _stmt_stack[-1].append(value_161)
                                                                    value_162 = _Cell("callback")
                                                                    _stmt_stack[-1].append(value_162)
                                                                    value_163 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_161, value_162)
                                                                    _stmt_stack[-1].append(value_163)
                                                                    value_164 = _Cell(value_163)
                                                                    _stmt_stack[-1].append(value_164)
                                                                    value_165 = local_t2p_l416_80449e707c_6.get()
                                                                    _stmt_stack[-1].append(value_165)
                                                                    value_166 = _Cell(value_165)
                                                                    _stmt_stack[-1].append(value_166)
                                                                    value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                                                                    _stmt_stack[-1].append(value_167)
                                                                    value_168 = _Cell(value_167)
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = local_t2p_l415_301f0c8f2d_2.get()
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = _Cell(value_169)
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = _roots.keep(_Vector([value_164, value_168, value_170], 3))
                                                                    local_t2p_l438_aa2616c465_171 = _roots.bind(_Cell(value_171))
                                                                value_173 = _roots.keep(local_t2p_l438_aa2616c465_171)
                                                                value_174 = value_173
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_155, value_157, value_159, value_175)
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = value_176
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_178)
                                                    with _roots.heap.statement_context:
                                                        value_180 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _Cell("isNullable")
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell("isNullable")
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_181, value_182, value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell(value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_188 = local_t2p_l434_82ee72bd7a_127
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = _roots.keep(_Vector([value_191], 1))
                                                                local_t2p_l439_3c123da189_192 = _roots.bind(_Cell(value_192))
                                                            value_194 = _roots.keep(local_t2p_l439_3c123da189_192)
                                                            value_195 = value_194
                                                        value_196 = _Cell(value_195)
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = _Cell("isNullable")
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = _Cell(True)
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_185, value_187, value_196, value_197, value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = _Cell(value_199)
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                                                        value_202 = not (value_201)
                                                        value_203 = value_202
                                                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                                                        if value_206:
                                                            with _roots.heap.statement_context:
                                                                value_207 = local_t2p_l434_82ee72bd7a_127
                                                                value_208 = _Cell(value_207)
                                                                _stmt_stack[-1].append(value_208)
                                                                value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                                                _stmt_stack[-1].append(value_209)
                                                                raise _Return(value_209)
                                                        else:
                                                            pass
                                            value_118()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_210():
                                                nonlocal local_t2p_l432_a407c87dff_111
                                                _stmt_stack.append([])
                                                try:
                                                    value_211 = local_t2p_l431_a3c7a6ae7b_106.get()
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = _Cell(value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = local_t2p_l432_a407c87dff_111
                                                    value_214 = value_213 + 1.0
                                                    value_215 = _Cell(value_214)
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_212, value_215)
                                                    local_t2p_l432_a407c87dff_111 = value_216
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_210()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_114:
                                if value_114.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l440_8d797c0d3a_216 = _roots.bind(_Cell(value_114.value))
                                        with _roots.heap.statement_context:
                                            value_218 = None
                                            try:
                                                try:
                                                    def value_220():
                                                        nonlocal local_t2p_l432_a407c87dff_111
                                                        with _roots.heap.statement_context:
                                                            value_221 = local_t2p_l431_a3c7a6ae7b_106.get()
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = _Cell(value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_223 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_222)
                                                    value_220()
                                                except _Thrown as value_219:
                                                    if value_219.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l441_8510a59661_223 = _roots.bind(_Cell(value_219.value))
                                                    else:
                                                        raise
                                            except BaseException as value_219:
                                                value_218 = value_219
                                            if not isinstance(value_218, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_218):
                                                        pass
                                                except BaseException as value_219:
                                                    value_218 = value_219
                                            if value_218 is not None:
                                                raise value_218
                                        _stmt_stack.append([])
                                        try:
                                            value_225 = local_t2p_l440_8d797c0d3a_216.get()
                                            _stmt_stack[-1].append(value_225)
                                            raise _Thrown("_exception_e18b50ad06c684", value_225, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_114:
                            value_113 = value_114
                        if not isinstance(value_113, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_113):
                                    _stmt_stack.append([])
                                    try:
                                        value_226 = local_t2p_l431_a3c7a6ae7b_106.get()
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = _Cell(value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_227)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_114:
                                value_113 = value_114
                        if value_113 is not None:
                            raise value_113
            _stmt_stack.append([])
            try:
                value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_229)
                raise _Return(value_229)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, local_t2p_l465_674f3ec0aa_4, local_t2p_l466_b2a921a891_5, local_t2p_l467_77efe3b9a4_6, local_t2p_l468_2160f67ed6_7, local_t2p_l469_aa49a37ac2_8, local_t2p_l470_0dc2b312c2_9):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_835ed3e487d3, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8 = True
    with state._heap.frame(state, (local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, local_t2p_l465_674f3ec0aa_4, local_t2p_l466_b2a921a891_5, local_t2p_l467_77efe3b9a4_6, local_t2p_l468_2160f67ed6_7, local_t2p_l469_aa49a37ac2_8, local_t2p_l470_0dc2b312c2_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("hook")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l471_c83676c4ec_13 = value_13
                _roots.scopes[-1].append(local_t2p_l471_c83676c4ec_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = _Cell("called")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l472_0e053d156a_17 = value_17
                _roots.scopes[-1].append(local_t2p_l472_0e053d156a_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = _Cell("next")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l473_c953517ffb_21 = value_21
                _roots.scopes[-1].append(local_t2p_l473_c953517ffb_21)
            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l464_06b95a23fa_3.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l466_b2a921a891_5.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_26, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l474_1c07885d0b_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l474_1c07885d0b_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = local_t2p_l474_1c07885d0b_31
                            value_34 = value_33.tag
                            value_35 = value_34 == 0
                            value_36 = value_35
                            if not value_35:
                                value_37 = local_t2p_l474_1c07885d0b_31
                                value_38 = value_37.tag
                                value_39 = value_38 == 1
                                value_36 = value_39
                            if value_36:
                                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_41)
                                value_40 = value_41
                            else:
                                value_42 = local_t2p_l474_1c07885d0b_31
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("removed")
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                                _stmt_stack[-1].append(value_45)
                                value_40 = value_45
                            value_46 = _roots.keep(value_40)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                        value_49 = value_48
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_49:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l466_b2a921a891_5.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("index")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    local_t2p_l475_7e914a0058_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l475_7e914a0058_55)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_57 = local_t2p_l475_7e914a0058_55
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_58, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l476_ffeb3cef7b_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l476_ffeb3cef7b_60)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_62 = local_t2p_l466_b2a921a891_5.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l476_ffeb3cef7b_60
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_63, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_67 = local_t2p_l475_7e914a0058_55
                                value_68 = value_67
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l471_c83676c4ec_13
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l464_06b95a23fa_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l466_b2a921a891_5.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("index")
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_76, value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l477_c38470c0d3_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l477_c38470c0d3_80)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l477_c38470c0d3_80
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(1.0)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_83, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l478_ae37251f97_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l478_ae37251f97_85)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_87 = local_t2p_l466_b2a921a891_5.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l478_ae37251f97_85
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_88, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = local_t2p_l477_c38470c0d3_80
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_74, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_96)
            except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l471_c83676c4ec_13
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                value_103 = not (value_102)
                value_104 = value_103
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                if value_107:
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l465_674f3ec0aa_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        with _roots.heap.scope_context:
                            try:
                                value_114 = _Vector([], 0)
                                local_t2p_l479_05409d6a8c_114 = _roots.bind(_Cell(value_114))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_116 = _roots.keep(local_t2p_l479_05409d6a8c_114)
                            value_117 = value_116
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("inner")
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(True)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_111, value_113, value_118, value_119, value_120)
                        _stmt_stack[-1].append(value_121)
                        _roots.operands[0].append(value_121)
                        return value_121
                    except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l472_0e053d156a_17
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = False
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_123, value_126)
            except (_Return, _Thrown) as _stmt_error:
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
                value_128 = local_t2p_l473_c953517ffb_21
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("next")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(0.0)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(False)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(True)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l461_2459c399db_0.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l467_77efe3b9a4_6.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l472_0e053d156a_17
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                def value_141(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_142 = capture0.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture1.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture2.get()
                        value_147 = _Cell(value_146)
                        return value_141(value_143, value_145, value_147)
                    return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b), (state, capture0, capture1, capture2,))
                value_148 = _roots.keep(value_141(value_136, value_138, value_140))
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_130, value_131, value_132, value_133, value_134, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_151)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_153 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(True)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_153, value_154)
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l480_3616a0eccc_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l480_3616a0eccc_155)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_157 = local_t2p_l480_3616a0eccc_155
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = "apply"
                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                        _stmt_stack[-1].append(value_162)
                        local_t2p_l481_b96326ab50_162 = value_162
                        _roots.scopes[-1].append(local_t2p_l481_b96326ab50_162)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_164 = local_t2p_l480_3616a0eccc_155
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l481_b96326ab50_162
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                        _stmt_stack[-1].append(value_168)
                        local_t2p_l482_951451dd01_168 = value_168
                        _roots.scopes[-1].append(local_t2p_l482_951451dd01_168)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_170 = local_t2p_l482_951451dd01_168
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = local_t2p_l480_3616a0eccc_155
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = local_t2p_l481_b96326ab50_162
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_176 = local_t2p_l471_c83676c4ec_13
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell("callback")
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_179, value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l463_04970c883d_2.get()
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            with _roots.heap.scope_context:
                                try:
                                    value_187 = _Vector([], 0)
                                    local_t2p_l483_22f2ebc3d5_187 = _roots.bind(_Cell(value_187))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_189 = _roots.keep(local_t2p_l483_22f2ebc3d5_187)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = local_t2p_l462_8dbc4a143e_1.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_190, value_192)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_194 = local_t2p_l483_22f2ebc3d5_187.get()
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = local_t2p_l473_c953517ffb_21
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = value_194.capacity
                                    try:
                                        value_194.cells.append(_Cell(value_197))
                                        value_199 = len(value_194.cells)
                                        value_194.capacity = value_198 if value_199 <= value_198 else max(value_199, max(1, value_198 * 2))
                                        if value_194.capacity != value_198:
                                            value_194.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_200 = _roots.keep(local_t2p_l483_22f2ebc3d5_187)
                                value_201 = value_200
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = _roots.keep(_Vector([value_182, value_186, value_204], 3))
                            local_t2p_l484_6f79ce13b2_205 = _roots.bind(_Cell(value_205))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_207 = _roots.keep(local_t2p_l484_6f79ce13b2_205)
                        value_208 = value_207
                    value_209 = _Cell(value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_209)
                    _stmt_stack[-1].append(value_210)
                    value_211 = value_210
                _roots.operands[0].append(value_211)
                return value_211
            except (_Return, _Thrown) as _stmt_error:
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
                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_212)
                return value_212
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
