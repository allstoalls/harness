# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2 = False
def fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4):
    "Generated function: fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2"
    global _linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2, unit_0d6800c00f43, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f3557233179, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0e25d4f9ffb, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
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
        _linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l39_f5e4bdac94_4.get()
                        local_t2p_l40_8779ef86a9_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l40_8779ef86a9_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        value_12 = _Cell("Map")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l41_2e65edf862_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l41_2e65edf862_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_15, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_11 = value_21
                    else:
                        value_22 = local_t2p_l40_8779ef86a9_6
                        value_11 = value_22
                    value_23 = _roots.keep(value_11)
                local_t2p_l42_cf6373f4d7_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("cached")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l43_afdf41e8b9_27 = value_27
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("result")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l44_98e87f3811_31 = _roots.bind(_Cell(value_31))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_33 = local_t2p_l38_1ba6fabe56_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                        value_36 = not (value_35)
                        value_37 = value_36
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l45_43479e4ff3_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l45_43479e4ff3_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                    if value_42:
                        value_44 = local_t2p_l45_43479e4ff3_38
                        value_43 = value_44
                    else:
                        value_45 = local_t2p_l38_1ba6fabe56_3.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_46)
                        value_48 = value_47
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "object"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_50, value_53)
                        value_55 = not (value_54)
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        value_43 = value_57
                    value_58 = _roots.keep(value_43)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l38_1ba6fabe56_3.get()
                        _stmt_stack[-1].append(value_61)
                        raise _Return(value_61)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = _Cell("vendor_cosmokit_src_types_ts:312")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("is")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(2.0)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(True)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_68()
                    return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_62, value_63, value_64, value_65, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        value_75 = "Date"
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                        value_77 = _Cell(value_76)
                        value_78 = local_t2p_l38_1ba6fabe56_3.get()
                        value_79 = _Cell(value_78)
                        value_80 = _Vector([value_77, value_79], 2)
                        local_t2p_l46_1d7e83e9bb_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l46_1d7e83e9bb_80)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("is")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_72, value_74, value_84, value_85, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                if value_89:
                    _stmt_stack.append([])
                    try:
                        value_90 = _Cell("Date")
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(True)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_90, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = local_t2p_l38_1ba6fabe56_3.get()
                                        local_t2p_l47_e24738c294_94 = value_94
                                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_94)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_96 = local_t2p_l47_e24738c294_94
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = "valueOf"
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_97, value_100)
                                        _stmt_stack[-1].append(value_101)
                                        local_t2p_l48_6e13c3f6c3_101 = value_101
                                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_101)
                                    with _roots.heap.statement_context:
                                        value_103 = local_t2p_l47_e24738c294_94
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l48_6e13c3f6c3_101
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_104, value_106)
                                        _stmt_stack[-1].append(value_107)
                                        local_t2p_l49_dfa465f779_107 = value_107
                                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_107)
                                    value_109 = local_t2p_l49_dfa465f779_107
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l47_e24738c294_94
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l48_6e13c3f6c3_101
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_115 = _Vector([], 0)
                                            local_t2p_l50_a93244f920_115 = _roots.bind(_Cell(value_115))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_117 = _roots.keep(local_t2p_l50_a93244f920_115)
                                        value_118 = value_117
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_110, value_112, value_114, value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = value_120
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _roots.keep(_Vector([value_122], 1))
                                local_t2p_l51_495981ac44_123 = _roots.bind(_Cell(value_123))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_125 = _roots.keep(local_t2p_l51_495981ac44_123)
                            value_126 = value_125
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_93, value_127)
                        _stmt_stack[-1].append(value_128)
                        raise _Return(value_128)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_129 = _Cell("vendor_cosmokit_src_types_ts:312")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("is")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(2.0)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(True)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(True)
                _stmt_stack[-1].append(value_134)
                def value_135():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_135()
                    return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                value_136 = _roots.keep(value_135())
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_129, value_130, value_131, value_132, value_133, value_134, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                with _roots.heap.scope_context:
                    try:
                        value_142 = "RegExp"
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                        value_144 = _Cell(value_143)
                        value_145 = local_t2p_l38_1ba6fabe56_3.get()
                        value_146 = _Cell(value_145)
                        value_147 = _Vector([value_144, value_146], 2)
                        local_t2p_l52_4223434bf1_147 = _roots.bind(_Cell(value_147))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_149 = _roots.keep(local_t2p_l52_4223434bf1_147)
                    value_150 = value_149
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("is")
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(True)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_139, value_141, value_151, value_152, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_155)
                if value_156:
                    _stmt_stack.append([])
                    try:
                        value_157 = _Cell("RegExp")
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(True)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_157, value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_161 = local_t2p_l38_1ba6fabe56_3.get()
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell("source")
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l38_1ba6fabe56_3.get()
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell("flags")
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _roots.keep(_Vector([value_165, value_170], 2))
                                local_t2p_l53_5fc9cb59f5_171 = _roots.bind(_Cell(value_171))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l53_5fc9cb59f5_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_160, value_175)
                        _stmt_stack[-1].append(value_176)
                        raise _Return(value_176)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_177 = _Cell("vendor_cosmokit_src_types_ts:974")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("isArrayBufferLike")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(1.0)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(True)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(True)
                _stmt_stack[-1].append(value_182)
                def value_183():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_183()
                    return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771), (state, ))
                value_184 = _roots.keep(value_183())
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_177, value_178, value_179, value_180, value_181, value_182, value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                with _roots.heap.scope_context:
                    try:
                        value_190 = local_t2p_l38_1ba6fabe56_3.get()
                        value_191 = _Cell(value_190)
                        value_192 = _Vector([value_191], 1)
                        local_t2p_l54_0591951947_192 = _roots.bind(_Cell(value_192))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_194 = _roots.keep(local_t2p_l54_0591951947_192)
                    value_195 = value_194
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell("isArrayBufferLike")
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(True)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_187, value_189, value_196, value_197, value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                if value_201:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_202 = local_t2p_l38_1ba6fabe56_3.get()
                                local_t2p_l55_88de113ff7_202 = value_202
                                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_202)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_204 = local_t2p_l55_88de113ff7_202
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = "slice"
                                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_205, value_208)
                                _stmt_stack[-1].append(value_209)
                                local_t2p_l56_3eec12e389_209 = value_209
                                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_209)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_211 = local_t2p_l55_88de113ff7_202
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l56_3eec12e389_209
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_212, value_214)
                                _stmt_stack[-1].append(value_215)
                                local_t2p_l57_b6d032597d_215 = value_215
                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_215)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_217 = local_t2p_l57_b6d032597d_215
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = local_t2p_l55_88de113ff7_202
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = local_t2p_l56_3eec12e389_209
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            with _roots.heap.scope_context:
                                try:
                                    value_223 = 0.0
                                    value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_223,))
                                    value_225 = _Cell(value_224)
                                    value_226 = _Vector([value_225], 1)
                                    local_t2p_l58_6c79e4146d_226 = _roots.bind(_Cell(value_226))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_228 = _roots.keep(local_t2p_l58_6c79e4146d_226)
                                value_229 = value_228
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_218, value_220, value_222, value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = value_231
                        raise _Return(value_232)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_233 = _Cell("ArrayBuffer")
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(True)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_233, value_234)
                        _stmt_stack[-1].append(value_235)
                        local_t2p_l59_1390630493_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l59_1390630493_235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_237 = local_t2p_l59_1390630493_235
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = "isView"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_238, value_241)
                        _stmt_stack[-1].append(value_242)
                        local_t2p_l60_9f8a8b22eb_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_242)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_244 = local_t2p_l59_1390630493_235
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l60_9f8a8b22eb_242
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_245, value_247)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l61_2f58a2b6a6_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_250 = local_t2p_l61_2f58a2b6a6_248
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = local_t2p_l59_1390630493_235
                    value_253 = _Cell(value_252)
                    _stmt_stack[-1].append(value_253)
                    value_254 = local_t2p_l60_9f8a8b22eb_242
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    with _roots.heap.scope_context:
                        try:
                            value_256 = local_t2p_l38_1ba6fabe56_3.get()
                            value_257 = _Cell(value_256)
                            value_258 = _Vector([value_257], 1)
                            local_t2p_l62_b3013a9588_258 = _roots.bind(_Cell(value_258))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_260 = _roots.keep(local_t2p_l62_b3013a9588_258)
                        value_261 = value_260
                    value_262 = _Cell(value_261)
                    _stmt_stack[-1].append(value_262)
                    value_263 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_251, value_253, value_255, value_262)
                    _stmt_stack[-1].append(value_263)
                    value_264 = value_263
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_265)
                if value_266:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_267 = local_t2p_l38_1ba6fabe56_3.get()
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = _Cell("buffer")
                                _stmt_stack[-1].append(value_269)
                                value_270 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_268, value_269)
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
                            _stmt_stack.append([])
                            try:
                                value_272 = local_t2p_l63_db453540ac_270
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = "slice"
                                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                                _stmt_stack[-1].append(value_275)
                                value_276 = _Cell(value_275)
                                _stmt_stack[-1].append(value_276)
                                value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_273, value_276)
                                _stmt_stack[-1].append(value_277)
                                local_t2p_l64_adcd6ff785_277 = value_277
                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_277)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_279 = local_t2p_l63_db453540ac_270
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = local_t2p_l64_adcd6ff785_277
                                value_282 = _Cell(value_281)
                                _stmt_stack[-1].append(value_282)
                                value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_280, value_282)
                                _stmt_stack[-1].append(value_283)
                                local_t2p_l65_f9c133897b_283 = value_283
                                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_283)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_285 = local_t2p_l65_f9c133897b_283
                            value_286 = _Cell(value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = local_t2p_l63_db453540ac_270
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = local_t2p_l64_adcd6ff785_277
                            value_290 = _Cell(value_289)
                            _stmt_stack[-1].append(value_290)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_291 = local_t2p_l38_1ba6fabe56_3.get()
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = _Cell(value_291)
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = _Cell("byteOffset")
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_292, value_293)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = local_t2p_l38_1ba6fabe56_3.get()
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = _Cell(value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell("byteOffset")
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_297, value_298)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = local_t2p_l38_1ba6fabe56_3.get()
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell("byteLength")
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_302, value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_300, value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _roots.keep(_Vector([value_295, value_307], 2))
                                    local_t2p_l66_5e235f308e_308 = _roots.bind(_Cell(value_308))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_310 = _roots.keep(local_t2p_l66_5e235f308e_308)
                                value_311 = value_310
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_286, value_288, value_290, value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = value_313
                        raise _Return(value_314)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_315 = local_t2p_l43_afdf41e8b9_27
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                with _roots.heap.scope_context:
                    try:
                        value_317 = local_t2p_l42_cf6373f4d7_23.get()
                        local_t2p_l67_c324e1f797_317 = value_317
                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_317)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l67_c324e1f797_317
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = "get"
                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_320, value_323)
                        _stmt_stack[-1].append(value_324)
                        local_t2p_l68_7c1e8a52bd_324 = value_324
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_324)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_326 = local_t2p_l67_c324e1f797_317
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = local_t2p_l68_7c1e8a52bd_324
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_327, value_329)
                        _stmt_stack[-1].append(value_330)
                        local_t2p_l69_b7c6e616fa_330 = value_330
                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_330)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_332 = local_t2p_l69_b7c6e616fa_330
                    value_333 = _Cell(value_332)
                    _stmt_stack[-1].append(value_333)
                    value_334 = local_t2p_l67_c324e1f797_317
                    value_335 = _Cell(value_334)
                    _stmt_stack[-1].append(value_335)
                    value_336 = local_t2p_l68_7c1e8a52bd_324
                    value_337 = _Cell(value_336)
                    _stmt_stack[-1].append(value_337)
                    with _roots.heap.scope_context:
                        try:
                            value_338 = local_t2p_l38_1ba6fabe56_3.get()
                            value_339 = _Cell(value_338)
                            value_340 = _Vector([value_339], 1)
                            local_t2p_l70_df915044d4_340 = _roots.bind(_Cell(value_340))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_342 = _roots.keep(local_t2p_l70_df915044d4_340)
                        value_343 = value_342
                    value_344 = _Cell(value_343)
                    _stmt_stack[-1].append(value_344)
                    value_345 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_333, value_335, value_337, value_344)
                    _stmt_stack[-1].append(value_345)
                    value_346 = value_345
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_316, value_347)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_349 = local_t2p_l43_afdf41e8b9_27
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_352)
                if value_353:
                    _stmt_stack.append([])
                    try:
                        value_354 = local_t2p_l43_afdf41e8b9_27
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                        _stmt_stack[-1].append(value_356)
                        raise _Return(value_356)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_357 = _Cell("Array")
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell(True)
                        _stmt_stack[-1].append(value_358)
                        value_359 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_357, value_358)
                        _stmt_stack[-1].append(value_359)
                        local_t2p_l71_410ee583b3_359 = value_359
                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_359)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_361 = local_t2p_l71_410ee583b3_359
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = "isArray"
                        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_363,))
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_362, value_365)
                        _stmt_stack[-1].append(value_366)
                        local_t2p_l72_8a8b358134_366 = value_366
                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_366)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_368 = local_t2p_l71_410ee583b3_359
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = local_t2p_l72_8a8b358134_366
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_369, value_371)
                        _stmt_stack[-1].append(value_372)
                        local_t2p_l73_0c46b7f83c_372 = value_372
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_372)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_374 = local_t2p_l73_0c46b7f83c_372
                    value_375 = _Cell(value_374)
                    _stmt_stack[-1].append(value_375)
                    value_376 = local_t2p_l71_410ee583b3_359
                    value_377 = _Cell(value_376)
                    _stmt_stack[-1].append(value_377)
                    value_378 = local_t2p_l72_8a8b358134_366
                    value_379 = _Cell(value_378)
                    _stmt_stack[-1].append(value_379)
                    with _roots.heap.scope_context:
                        try:
                            value_380 = local_t2p_l38_1ba6fabe56_3.get()
                            value_381 = _Cell(value_380)
                            value_382 = _Vector([value_381], 1)
                            local_t2p_l74_dfd2936577_382 = _roots.bind(_Cell(value_382))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_384 = _roots.keep(local_t2p_l74_dfd2936577_382)
                        value_385 = value_384
                    value_386 = _Cell(value_385)
                    _stmt_stack[-1].append(value_386)
                    value_387 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_375, value_377, value_379, value_386)
                    _stmt_stack[-1].append(value_387)
                    value_388 = value_387
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_389)
                if value_390:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_391 = _Cell("result")
                            _stmt_stack[-1].append(value_391)
                            value_392 = _Cell(False)
                            _stmt_stack[-1].append(value_392)
                            value_393 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_391, value_392)
                            _stmt_stack[-1].append(value_393)
                            local_t2p_l75_8904cfc5f1_393 = value_393
                            _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_393)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_395 = local_t2p_l75_8904cfc5f1_393
                            value_396 = _Cell(value_395)
                            _stmt_stack[-1].append(value_396)
                            with _roots.heap.scope_context:
                                try:
                                    value_397 = _Vector([], 0)
                                    local_t2p_l76_7abea40ec6_397 = _roots.bind(_Cell(value_397))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_399 = _roots.keep(local_t2p_l76_7abea40ec6_397)
                                value_400 = value_399
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            value_402 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_401)
                            _stmt_stack[-1].append(value_402)
                            value_403 = _Cell(value_402)
                            _stmt_stack[-1].append(value_403)
                            value_404 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_396, value_403)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_405 = local_t2p_l42_cf6373f4d7_23.get()
                                    local_t2p_l77_93acd82ba8_405 = value_405
                                    _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_405)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_407 = local_t2p_l77_93acd82ba8_405
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = "set"
                                    value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = _Cell(value_410)
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_408, value_411)
                                    _stmt_stack[-1].append(value_412)
                                    local_t2p_l78_74f2c69a00_412 = value_412
                                    _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_412)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_414 = local_t2p_l77_93acd82ba8_405
                                    value_415 = _Cell(value_414)
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = local_t2p_l78_74f2c69a00_412
                                    value_417 = _Cell(value_416)
                                    _stmt_stack[-1].append(value_417)
                                    value_418 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_415, value_417)
                                    _stmt_stack[-1].append(value_418)
                                    local_t2p_l79_e582939d8a_418 = value_418
                                    _roots.scopes[-1].append(local_t2p_l79_e582939d8a_418)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_420 = local_t2p_l79_e582939d8a_418
                                value_421 = _Cell(value_420)
                                _stmt_stack[-1].append(value_421)
                                value_422 = local_t2p_l77_93acd82ba8_405
                                value_423 = _Cell(value_422)
                                _stmt_stack[-1].append(value_423)
                                value_424 = local_t2p_l78_74f2c69a00_412
                                value_425 = _Cell(value_424)
                                _stmt_stack[-1].append(value_425)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_426 = local_t2p_l38_1ba6fabe56_3.get()
                                        _stmt_stack[-1].append(value_426)
                                        value_427 = _Cell(value_426)
                                        _stmt_stack[-1].append(value_427)
                                        value_428 = local_t2p_l75_8904cfc5f1_393
                                        value_429 = _Cell(value_428)
                                        _stmt_stack[-1].append(value_429)
                                        value_430 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_429)
                                        _stmt_stack[-1].append(value_430)
                                        value_431 = _Cell(value_430)
                                        _stmt_stack[-1].append(value_431)
                                        value_432 = _roots.keep(_Vector([value_427, value_431], 2))
                                        local_t2p_l80_57d75c6e32_432 = _roots.bind(_Cell(value_432))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_434 = _roots.keep(local_t2p_l80_57d75c6e32_432)
                                    value_435 = value_434
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                value_437 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_421, value_423, value_425, value_436)
                                _stmt_stack[-1].append(value_437)
                                value_438 = value_437
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_439 = local_t2p_l38_1ba6fabe56_3.get()
                                    local_t2p_l81_ac80d6242e_439 = value_439
                                    _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_439)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_441 = local_t2p_l81_ac80d6242e_439
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = "forEach"
                                    value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = _Cell(value_444)
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_442, value_445)
                                    _stmt_stack[-1].append(value_446)
                                    local_t2p_l82_620cd159b2_446 = value_446
                                    _roots.scopes[-1].append(local_t2p_l82_620cd159b2_446)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_448 = local_t2p_l81_ac80d6242e_439
                                    value_449 = _Cell(value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = local_t2p_l82_620cd159b2_446
                                    value_451 = _Cell(value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_449, value_451)
                                    _stmt_stack[-1].append(value_452)
                                    local_t2p_l83_8862fa430a_452 = value_452
                                    _roots.scopes[-1].append(local_t2p_l83_8862fa430a_452)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_454 = local_t2p_l83_8862fa430a_452
                                value_455 = _Cell(value_454)
                                _stmt_stack[-1].append(value_455)
                                value_456 = local_t2p_l81_ac80d6242e_439
                                value_457 = _Cell(value_456)
                                _stmt_stack[-1].append(value_457)
                                value_458 = local_t2p_l82_620cd159b2_446
                                value_459 = _Cell(value_458)
                                _stmt_stack[-1].append(value_459)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_460 = _Cell("")
                                        _stmt_stack[-1].append(value_460)
                                        value_461 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_461)
                                        value_462 = _Cell("")
                                        _stmt_stack[-1].append(value_462)
                                        value_463 = _Cell(False)
                                        _stmt_stack[-1].append(value_463)
                                        value_464 = _Cell(True)
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = local_t2p_l42_cf6373f4d7_23.get()
                                        _stmt_stack[-1].append(value_465)
                                        value_466 = _Cell(value_465)
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = local_t2p_l75_8904cfc5f1_393
                                        value_468 = _Cell(value_467)
                                        _stmt_stack[-1].append(value_468)
                                        def value_469(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_470 = capture0.get()
                                                value_471 = _storage._copy_e18b50ad06c684(value_470, True)
                                                value_472 = _Cell(value_471)
                                                value_473 = capture1.get()
                                                value_474 = _Cell(value_473)
                                                return value_469(value_472, value_474)
                                            return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20), (state, capture0, capture1,))
                                        value_475 = _roots.keep(value_469(value_466, value_468))
                                        value_476 = _Cell(value_475)
                                        _stmt_stack[-1].append(value_476)
                                        value_477 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_460, value_461, value_462, value_463, value_464, value_476)
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = _Cell(value_477)
                                        _stmt_stack[-1].append(value_478)
                                        value_479 = _roots.keep(_Vector([value_478], 1))
                                        local_t2p_l84_b80febd6a6_479 = _roots.bind(_Cell(value_479))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_481 = _roots.keep(local_t2p_l84_b80febd6a6_479)
                                    value_482 = value_481
                                value_483 = _Cell(value_482)
                                _stmt_stack[-1].append(value_483)
                                value_484 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_455, value_457, value_459, value_483)
                                _stmt_stack[-1].append(value_484)
                                value_485 = value_484
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_486 = local_t2p_l75_8904cfc5f1_393
                            value_487 = _Cell(value_486)
                            _stmt_stack[-1].append(value_487)
                            value_488 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_487)
                            _stmt_stack[-1].append(value_488)
                            raise _Return(value_488)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_489 = local_t2p_l44_98e87f3811_31.get()
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_491 = _Cell("Object")
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(True)
                        _stmt_stack[-1].append(value_492)
                        value_493 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_491, value_492)
                        _stmt_stack[-1].append(value_493)
                        local_t2p_l85_d19e62c43f_493 = value_493
                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_493)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_495 = local_t2p_l85_d19e62c43f_493
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = "create"
                        value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_497,))
                        _stmt_stack[-1].append(value_498)
                        value_499 = _Cell(value_498)
                        _stmt_stack[-1].append(value_499)
                        value_500 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_496, value_499)
                        _stmt_stack[-1].append(value_500)
                        local_t2p_l86_e42fdd540d_500 = value_500
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_500)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_502 = local_t2p_l85_d19e62c43f_493
                        value_503 = _Cell(value_502)
                        _stmt_stack[-1].append(value_503)
                        value_504 = local_t2p_l86_e42fdd540d_500
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        value_506 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_503, value_505)
                        _stmt_stack[-1].append(value_506)
                        local_t2p_l87_b8501ed3b0_506 = value_506
                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_506)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_508 = local_t2p_l87_b8501ed3b0_506
                    value_509 = _Cell(value_508)
                    _stmt_stack[-1].append(value_509)
                    value_510 = local_t2p_l85_d19e62c43f_493
                    value_511 = _Cell(value_510)
                    _stmt_stack[-1].append(value_511)
                    value_512 = local_t2p_l86_e42fdd540d_500
                    value_513 = _Cell(value_512)
                    _stmt_stack[-1].append(value_513)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_514 = _Cell("Object")
                                    _stmt_stack[-1].append(value_514)
                                    value_515 = _Cell(True)
                                    _stmt_stack[-1].append(value_515)
                                    value_516 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_514, value_515)
                                    _stmt_stack[-1].append(value_516)
                                    local_t2p_l88_53a4f681e3_516 = value_516
                                    _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_516)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_518 = local_t2p_l88_53a4f681e3_516
                                    value_519 = _Cell(value_518)
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = "getPrototypeOf"
                                    value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_520,))
                                    _stmt_stack[-1].append(value_521)
                                    value_522 = _Cell(value_521)
                                    _stmt_stack[-1].append(value_522)
                                    value_523 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_519, value_522)
                                    _stmt_stack[-1].append(value_523)
                                    local_t2p_l89_8ab40717a2_523 = value_523
                                    _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_523)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_525 = local_t2p_l88_53a4f681e3_516
                                    value_526 = _Cell(value_525)
                                    _stmt_stack[-1].append(value_526)
                                    value_527 = local_t2p_l89_8ab40717a2_523
                                    value_528 = _Cell(value_527)
                                    _stmt_stack[-1].append(value_528)
                                    value_529 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_526, value_528)
                                    _stmt_stack[-1].append(value_529)
                                    local_t2p_l90_7eadb0def4_529 = value_529
                                    _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_529)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_531 = local_t2p_l90_7eadb0def4_529
                                value_532 = _Cell(value_531)
                                _stmt_stack[-1].append(value_532)
                                value_533 = local_t2p_l88_53a4f681e3_516
                                value_534 = _Cell(value_533)
                                _stmt_stack[-1].append(value_534)
                                value_535 = local_t2p_l89_8ab40717a2_523
                                value_536 = _Cell(value_535)
                                _stmt_stack[-1].append(value_536)
                                with _roots.heap.scope_context:
                                    try:
                                        value_537 = local_t2p_l38_1ba6fabe56_3.get()
                                        value_538 = _Cell(value_537)
                                        value_539 = _Vector([value_538], 1)
                                        local_t2p_l91_73f9084c56_539 = _roots.bind(_Cell(value_539))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_541 = _roots.keep(local_t2p_l91_73f9084c56_539)
                                    value_542 = value_541
                                value_543 = _Cell(value_542)
                                _stmt_stack[-1].append(value_543)
                                value_544 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_532, value_534, value_536, value_543)
                                _stmt_stack[-1].append(value_544)
                                value_545 = value_544
                            value_546 = _Cell(value_545)
                            _stmt_stack[-1].append(value_546)
                            value_547 = _roots.keep(_Vector([value_546], 1))
                            local_t2p_l92_887e886a3b_547 = _roots.bind(_Cell(value_547))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_549 = _roots.keep(local_t2p_l92_887e886a3b_547)
                        value_550 = value_549
                    value_551 = _Cell(value_550)
                    _stmt_stack[-1].append(value_551)
                    value_552 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_509, value_511, value_513, value_551)
                    _stmt_stack[-1].append(value_552)
                    value_553 = value_552
                value_554 = _Cell(value_553)
                _stmt_stack[-1].append(value_554)
                value_555 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_490, value_554)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_556 = local_t2p_l42_cf6373f4d7_23.get()
                        local_t2p_l93_bae8f70828_556 = value_556
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_556)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_558 = local_t2p_l93_bae8f70828_556
                        value_559 = _Cell(value_558)
                        _stmt_stack[-1].append(value_559)
                        value_560 = "set"
                        value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_560,))
                        _stmt_stack[-1].append(value_561)
                        value_562 = _Cell(value_561)
                        _stmt_stack[-1].append(value_562)
                        value_563 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_559, value_562)
                        _stmt_stack[-1].append(value_563)
                        local_t2p_l94_457d2acd90_563 = value_563
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_563)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_565 = local_t2p_l93_bae8f70828_556
                        value_566 = _Cell(value_565)
                        _stmt_stack[-1].append(value_566)
                        value_567 = local_t2p_l94_457d2acd90_563
                        value_568 = _Cell(value_567)
                        _stmt_stack[-1].append(value_568)
                        value_569 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_566, value_568)
                        _stmt_stack[-1].append(value_569)
                        local_t2p_l95_83189293b8_569 = value_569
                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_569)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_571 = local_t2p_l95_83189293b8_569
                    value_572 = _Cell(value_571)
                    _stmt_stack[-1].append(value_572)
                    value_573 = local_t2p_l93_bae8f70828_556
                    value_574 = _Cell(value_573)
                    _stmt_stack[-1].append(value_574)
                    value_575 = local_t2p_l94_457d2acd90_563
                    value_576 = _Cell(value_575)
                    _stmt_stack[-1].append(value_576)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_577 = local_t2p_l38_1ba6fabe56_3.get()
                            _stmt_stack[-1].append(value_577)
                            value_578 = _Cell(value_577)
                            _stmt_stack[-1].append(value_578)
                            value_579 = local_t2p_l44_98e87f3811_31.get()
                            _stmt_stack[-1].append(value_579)
                            value_580 = _Cell(value_579)
                            _stmt_stack[-1].append(value_580)
                            value_581 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_580)
                            _stmt_stack[-1].append(value_581)
                            value_582 = _Cell(value_581)
                            _stmt_stack[-1].append(value_582)
                            value_583 = _roots.keep(_Vector([value_578, value_582], 2))
                            local_t2p_l96_15cb31a92e_583 = _roots.bind(_Cell(value_583))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_585 = _roots.keep(local_t2p_l96_15cb31a92e_583)
                        value_586 = value_585
                    value_587 = _Cell(value_586)
                    _stmt_stack[-1].append(value_587)
                    value_588 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_572, value_574, value_576, value_587)
                    _stmt_stack[-1].append(value_588)
                    value_589 = value_588
            except (_Return, _Thrown) as _stmt_error:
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
                                value_590 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_590)
                                value_591 = _Cell(True)
                                _stmt_stack[-1].append(value_591)
                                value_592 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_590, value_591)
                                _stmt_stack[-1].append(value_592)
                                local_t2p_l97_710aa6b62f_592 = value_592
                                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_592)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_594 = local_t2p_l97_710aa6b62f_592
                                value_595 = _Cell(value_594)
                                _stmt_stack[-1].append(value_595)
                                value_596 = "ownKeys"
                                value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_596,))
                                _stmt_stack[-1].append(value_597)
                                value_598 = _Cell(value_597)
                                _stmt_stack[-1].append(value_598)
                                value_599 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_595, value_598)
                                _stmt_stack[-1].append(value_599)
                                local_t2p_l98_fb80d8a83a_599 = value_599
                                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_599)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_601 = local_t2p_l97_710aa6b62f_592
                                value_602 = _Cell(value_601)
                                _stmt_stack[-1].append(value_602)
                                value_603 = local_t2p_l98_fb80d8a83a_599
                                value_604 = _Cell(value_603)
                                _stmt_stack[-1].append(value_604)
                                value_605 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_602, value_604)
                                _stmt_stack[-1].append(value_605)
                                local_t2p_l99_92f082e013_605 = value_605
                                _roots.scopes[-1].append(local_t2p_l99_92f082e013_605)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_607 = local_t2p_l99_92f082e013_605
                            value_608 = _Cell(value_607)
                            _stmt_stack[-1].append(value_608)
                            value_609 = local_t2p_l97_710aa6b62f_592
                            value_610 = _Cell(value_609)
                            _stmt_stack[-1].append(value_610)
                            value_611 = local_t2p_l98_fb80d8a83a_599
                            value_612 = _Cell(value_611)
                            _stmt_stack[-1].append(value_612)
                            with _roots.heap.scope_context:
                                try:
                                    value_613 = local_t2p_l38_1ba6fabe56_3.get()
                                    value_614 = _Cell(value_613)
                                    value_615 = _Vector([value_614], 1)
                                    local_t2p_l100_b145b592de_615 = _roots.bind(_Cell(value_615))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_617 = _roots.keep(local_t2p_l100_b145b592de_615)
                                value_618 = value_617
                            value_619 = _Cell(value_618)
                            _stmt_stack[-1].append(value_619)
                            value_620 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_608, value_610, value_612, value_619)
                            _stmt_stack[-1].append(value_620)
                            value_621 = value_620
                        value_622 = _Cell(value_621)
                        _stmt_stack[-1].append(value_622)
                        value_623 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_622)
                        _stmt_stack[-1].append(value_623)
                        local_t2p_l101_11840e347f_623 = _roots.bind(_Cell(value_623))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_625 = local_t2p_l101_11840e347f_623.get()
                        _stmt_stack[-1].append(value_625)
                        value_626 = _Cell(value_625)
                        _stmt_stack[-1].append(value_626)
                        value_627 = _Cell(0.0)
                        _stmt_stack[-1].append(value_627)
                        value_628 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_626, value_627)
                        local_t2p_l102_cfdbf1cea5_628 = value_628
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_630 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_632 = local_t2p_l102_cfdbf1cea5_628
                                            value_633 = value_632 >= 0.0
                                            value_634 = value_633
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_634:
                                            break
                                        try:
                                            def value_635():
                                                nonlocal local_t2p_l102_cfdbf1cea5_628
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_636 = local_t2p_l101_11840e347f_623.get()
                                                        _stmt_stack[-1].append(value_636)
                                                        value_637 = _Cell(value_636)
                                                        _stmt_stack[-1].append(value_637)
                                                        value_638 = local_t2p_l102_cfdbf1cea5_628
                                                        value_639 = _Cell(value_638)
                                                        _stmt_stack[-1].append(value_639)
                                                        value_640 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_637, value_639)
                                                        _stmt_stack[-1].append(value_640)
                                                        local_t2p_l103_c6600a5705_640 = value_640
                                                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_640)
                                                    with _roots.heap.statement_context:
                                                        value_642 = _Cell("descriptor")
                                                        _stmt_stack[-1].append(value_642)
                                                        value_643 = _Cell(False)
                                                        _stmt_stack[-1].append(value_643)
                                                        value_644 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_642, value_643)
                                                        _stmt_stack[-1].append(value_644)
                                                        local_t2p_l104_7e36effbcb_644 = _roots.bind(_Cell(value_644))
                                                    with _roots.heap.statement_context:
                                                        value_646 = local_t2p_l104_7e36effbcb_644.get()
                                                        _stmt_stack[-1].append(value_646)
                                                        value_647 = _Cell(value_646)
                                                        _stmt_stack[-1].append(value_647)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_648 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_648)
                                                                local_t2p_l105_94afa48e74_648 = value_648
                                                                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_648)
                                                            with _roots.heap.statement_context:
                                                                value_650 = local_t2p_l105_94afa48e74_648
                                                                value_651 = _Cell(value_650)
                                                                _stmt_stack[-1].append(value_651)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_652 = _Cell("Reflect")
                                                                        _stmt_stack[-1].append(value_652)
                                                                        value_653 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_653)
                                                                        value_654 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_652, value_653)
                                                                        _stmt_stack[-1].append(value_654)
                                                                        local_t2p_l106_ce297db04e_654 = value_654
                                                                        _roots.scopes[-1].append(local_t2p_l106_ce297db04e_654)
                                                                    with _roots.heap.statement_context:
                                                                        value_656 = local_t2p_l106_ce297db04e_654
                                                                        value_657 = _Cell(value_656)
                                                                        _stmt_stack[-1].append(value_657)
                                                                        value_658 = "getOwnPropertyDescriptor"
                                                                        value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_658,))
                                                                        _stmt_stack[-1].append(value_659)
                                                                        value_660 = _Cell(value_659)
                                                                        _stmt_stack[-1].append(value_660)
                                                                        value_661 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_657, value_660)
                                                                        _stmt_stack[-1].append(value_661)
                                                                        local_t2p_l107_4e12ac27c8_661 = value_661
                                                                        _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_661)
                                                                    with _roots.heap.statement_context:
                                                                        value_663 = local_t2p_l106_ce297db04e_654
                                                                        value_664 = _Cell(value_663)
                                                                        _stmt_stack[-1].append(value_664)
                                                                        value_665 = local_t2p_l107_4e12ac27c8_661
                                                                        value_666 = _Cell(value_665)
                                                                        _stmt_stack[-1].append(value_666)
                                                                        value_667 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_664, value_666)
                                                                        _stmt_stack[-1].append(value_667)
                                                                        local_t2p_l108_d9cd7b3475_667 = value_667
                                                                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_667)
                                                                    value_669 = local_t2p_l108_d9cd7b3475_667
                                                                    value_670 = _Cell(value_669)
                                                                    _stmt_stack[-1].append(value_670)
                                                                    value_671 = local_t2p_l106_ce297db04e_654
                                                                    value_672 = _Cell(value_671)
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = local_t2p_l107_4e12ac27c8_661
                                                                    value_674 = _Cell(value_673)
                                                                    _stmt_stack[-1].append(value_674)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_675 = local_t2p_l38_1ba6fabe56_3.get()
                                                                            value_676 = _Cell(value_675)
                                                                            value_677 = local_t2p_l103_c6600a5705_640
                                                                            value_678 = _Cell(value_677)
                                                                            value_679 = _Vector([value_676, value_678], 2)
                                                                            local_t2p_l109_9cb708f1bd_679 = _roots.bind(_Cell(value_679))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_681 = _roots.keep(local_t2p_l109_9cb708f1bd_679)
                                                                        value_682 = value_681
                                                                    value_683 = _Cell(value_682)
                                                                    _stmt_stack[-1].append(value_683)
                                                                    value_684 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_670, value_672, value_674, value_683)
                                                                    _stmt_stack[-1].append(value_684)
                                                                    value_685 = value_684
                                                                value_686 = _Cell(value_685)
                                                                _stmt_stack[-1].append(value_686)
                                                                value_687 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_651, value_686)
                                                            value_688 = local_t2p_l105_94afa48e74_648
                                                            value_689 = value_688
                                                        value_690 = _Cell(value_689)
                                                        _stmt_stack[-1].append(value_690)
                                                        value_691 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_647, value_690)
                                                    with _roots.heap.statement_context:
                                                        value_692 = local_t2p_l104_7e36effbcb_644.get()
                                                        _stmt_stack[-1].append(value_692)
                                                        value_693 = _Cell(value_692)
                                                        _stmt_stack[-1].append(value_693)
                                                        value_694 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_693)
                                                        _stmt_stack[-1].append(value_694)
                                                        value_695 = _Cell(value_694)
                                                        _stmt_stack[-1].append(value_695)
                                                        value_696 = "value"
                                                        value_697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_696,))
                                                        _stmt_stack[-1].append(value_697)
                                                        value_698 = _Cell(value_697)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_695, value_698)
                                                        value_700 = value_699
                                                        value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_700,))
                                                        _stmt_stack[-1].append(value_701)
                                                        value_702 = _Cell(value_701)
                                                        _stmt_stack[-1].append(value_702)
                                                        value_703 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_702)
                                                        if value_703:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_704 = local_t2p_l104_7e36effbcb_644.get()
                                                                        _stmt_stack[-1].append(value_704)
                                                                        value_705 = _Cell(value_704)
                                                                        _stmt_stack[-1].append(value_705)
                                                                        value_706 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_705)
                                                                        _stmt_stack[-1].append(value_706)
                                                                        local_t2p_l110_ea352cdc7a_706 = value_706
                                                                        _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_706)
                                                                    try:
                                                                        value_708 = "value"
                                                                        value_709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_708,))
                                                                        local_t2p_l111_90fcc95819_709 = value_709
                                                                        _roots.scopes[-1].append(local_t2p_l111_90fcc95819_709)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_711 = _Cell("Reflect")
                                                                                    _stmt_stack[-1].append(value_711)
                                                                                    value_712 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_712)
                                                                                    value_713 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_711, value_712)
                                                                                    _stmt_stack[-1].append(value_713)
                                                                                    local_t2p_l112_d2555c70f0_713 = value_713
                                                                                    _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_713)
                                                                                with _roots.heap.statement_context:
                                                                                    value_715 = local_t2p_l112_d2555c70f0_713
                                                                                    value_716 = _Cell(value_715)
                                                                                    _stmt_stack[-1].append(value_716)
                                                                                    value_717 = "apply"
                                                                                    value_718 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_717,))
                                                                                    _stmt_stack[-1].append(value_718)
                                                                                    value_719 = _Cell(value_718)
                                                                                    _stmt_stack[-1].append(value_719)
                                                                                    value_720 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_716, value_719)
                                                                                    _stmt_stack[-1].append(value_720)
                                                                                    local_t2p_l113_2af19f2002_720 = value_720
                                                                                    _roots.scopes[-1].append(local_t2p_l113_2af19f2002_720)
                                                                                with _roots.heap.statement_context:
                                                                                    value_722 = local_t2p_l112_d2555c70f0_713
                                                                                    value_723 = _Cell(value_722)
                                                                                    _stmt_stack[-1].append(value_723)
                                                                                    value_724 = local_t2p_l113_2af19f2002_720
                                                                                    value_725 = _Cell(value_724)
                                                                                    _stmt_stack[-1].append(value_725)
                                                                                    value_726 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_723, value_725)
                                                                                    _stmt_stack[-1].append(value_726)
                                                                                    local_t2p_l114_c1b047f1d0_726 = value_726
                                                                                    _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_726)
                                                                                value_728 = local_t2p_l114_c1b047f1d0_726
                                                                                value_729 = _Cell(value_728)
                                                                                _stmt_stack[-1].append(value_729)
                                                                                value_730 = local_t2p_l112_d2555c70f0_713
                                                                                value_731 = _Cell(value_730)
                                                                                _stmt_stack[-1].append(value_731)
                                                                                value_732 = local_t2p_l113_2af19f2002_720
                                                                                value_733 = _Cell(value_732)
                                                                                _stmt_stack[-1].append(value_733)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_734 = _Cell("vendor_cosmokit_src_types_ts:3574")
                                                                                        _stmt_stack[-1].append(value_734)
                                                                                        value_735 = _Cell("clone")
                                                                                        _stmt_stack[-1].append(value_735)
                                                                                        value_736 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_736)
                                                                                        value_737 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_737)
                                                                                        value_738 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_738)
                                                                                        value_739 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_739)
                                                                                        def value_740():
                                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                                return unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                            def clone():
                                                                                                return value_740()
                                                                                            return _Function(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6, invoke, clone, state._function_code(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6), (state, ))
                                                                                        value_741 = _roots.keep(value_740())
                                                                                        value_742 = _Cell(value_741)
                                                                                        _stmt_stack[-1].append(value_742)
                                                                                        value_743 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_734, value_735, value_736, value_737, value_738, value_739, value_742)
                                                                                        _stmt_stack[-1].append(value_743)
                                                                                        value_744 = _Cell(value_743)
                                                                                        _stmt_stack[-1].append(value_744)
                                                                                        value_745 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                        _stmt_stack[-1].append(value_745)
                                                                                        value_746 = _Cell(value_745)
                                                                                        _stmt_stack[-1].append(value_746)
                                                                                        def value_747():
                                                                                            nonlocal local_t2p_l102_cfdbf1cea5_628
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_748 = local_t2p_l104_7e36effbcb_644.get()
                                                                                                    _stmt_stack[-1].append(value_748)
                                                                                                    value_749 = _Cell(value_748)
                                                                                                    _stmt_stack[-1].append(value_749)
                                                                                                    value_750 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_749)
                                                                                                    _stmt_stack[-1].append(value_750)
                                                                                                    value_751 = _Cell(value_750)
                                                                                                    _stmt_stack[-1].append(value_751)
                                                                                                    value_752 = _Cell("value")
                                                                                                    _stmt_stack[-1].append(value_752)
                                                                                                    value_753 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_751, value_752)
                                                                                                    _stmt_stack[-1].append(value_753)
                                                                                                    value_754 = _Cell(value_753)
                                                                                                    _stmt_stack[-1].append(value_754)
                                                                                                    value_755 = local_t2p_l42_cf6373f4d7_23.get()
                                                                                                    _stmt_stack[-1].append(value_755)
                                                                                                    value_756 = _Cell(value_755)
                                                                                                    _stmt_stack[-1].append(value_756)
                                                                                                    value_757 = _roots.keep(_Vector([value_754, value_756], 2))
                                                                                                    local_t2p_l115_7d3eede67d_757 = _roots.bind(_Cell(value_757))
                                                                                                value_759 = _roots.keep(local_t2p_l115_7d3eede67d_757)
                                                                                                value_760 = value_759
                                                                                            return value_760
                                                                                        value_761 = _roots.keep(value_747())
                                                                                        value_762 = _Cell(value_761)
                                                                                        _stmt_stack[-1].append(value_762)
                                                                                        value_763 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_762)
                                                                                        _stmt_stack[-1].append(value_763)
                                                                                        value_764 = _Cell(value_763)
                                                                                        _stmt_stack[-1].append(value_764)
                                                                                        value_765 = _roots.keep(_Vector([value_744, value_746, value_764], 3))
                                                                                        local_t2p_l116_1b5eaeac14_765 = _roots.bind(_Cell(value_765))
                                                                                    value_767 = _roots.keep(local_t2p_l116_1b5eaeac14_765)
                                                                                    value_768 = value_767
                                                                                value_769 = _Cell(value_768)
                                                                                _stmt_stack[-1].append(value_769)
                                                                                value_770 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_729, value_731, value_733, value_769)
                                                                                _stmt_stack[-1].append(value_770)
                                                                                value_771 = value_770
                                                                            local_t2p_l117_eddef7ff3e_771 = value_771
                                                                            _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_771)
                                                                        with _roots.heap.statement_context:
                                                                            value_773 = local_t2p_l110_ea352cdc7a_706
                                                                            value_774 = _Cell(value_773)
                                                                            _stmt_stack[-1].append(value_774)
                                                                            value_775 = local_t2p_l111_90fcc95819_709
                                                                            value_776 = _Cell(value_775)
                                                                            _stmt_stack[-1].append(value_776)
                                                                            value_777 = local_t2p_l117_eddef7ff3e_771
                                                                            value_778 = _Cell(value_777)
                                                                            _stmt_stack[-1].append(value_778)
                                                                            value_779 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_779)
                                                                            value_780 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_774, value_776, value_778, value_779)
                                                                        value_781 = local_t2p_l117_eddef7ff3e_771
                                                                        value_782 = value_781
                                                                    value_783 = _roots.keep(value_782)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_784 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_784)
                                                                value_785 = _Cell(True)
                                                                _stmt_stack[-1].append(value_785)
                                                                value_786 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_784, value_785)
                                                                _stmt_stack[-1].append(value_786)
                                                                local_t2p_l118_0f6ac37989_786 = value_786
                                                                _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_786)
                                                            with _roots.heap.statement_context:
                                                                value_788 = local_t2p_l118_0f6ac37989_786
                                                                value_789 = _Cell(value_788)
                                                                _stmt_stack[-1].append(value_789)
                                                                value_790 = "defineProperty"
                                                                value_791 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_790,))
                                                                _stmt_stack[-1].append(value_791)
                                                                value_792 = _Cell(value_791)
                                                                _stmt_stack[-1].append(value_792)
                                                                value_793 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_789, value_792)
                                                                _stmt_stack[-1].append(value_793)
                                                                local_t2p_l119_ee62bc8e3f_793 = value_793
                                                                _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_793)
                                                            with _roots.heap.statement_context:
                                                                value_795 = local_t2p_l118_0f6ac37989_786
                                                                value_796 = _Cell(value_795)
                                                                _stmt_stack[-1].append(value_796)
                                                                value_797 = local_t2p_l119_ee62bc8e3f_793
                                                                value_798 = _Cell(value_797)
                                                                _stmt_stack[-1].append(value_798)
                                                                value_799 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_796, value_798)
                                                                _stmt_stack[-1].append(value_799)
                                                                local_t2p_l120_83e9545801_799 = value_799
                                                                _roots.scopes[-1].append(local_t2p_l120_83e9545801_799)
                                                            value_801 = local_t2p_l120_83e9545801_799
                                                            value_802 = _Cell(value_801)
                                                            _stmt_stack[-1].append(value_802)
                                                            value_803 = local_t2p_l118_0f6ac37989_786
                                                            value_804 = _Cell(value_803)
                                                            _stmt_stack[-1].append(value_804)
                                                            value_805 = local_t2p_l119_ee62bc8e3f_793
                                                            value_806 = _Cell(value_805)
                                                            _stmt_stack[-1].append(value_806)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_807 = local_t2p_l44_98e87f3811_31.get()
                                                                    _stmt_stack[-1].append(value_807)
                                                                    value_808 = _Cell(value_807)
                                                                    _stmt_stack[-1].append(value_808)
                                                                    value_809 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_808)
                                                                    _stmt_stack[-1].append(value_809)
                                                                    value_810 = _Cell(value_809)
                                                                    _stmt_stack[-1].append(value_810)
                                                                    value_811 = local_t2p_l103_c6600a5705_640
                                                                    value_812 = _Cell(value_811)
                                                                    _stmt_stack[-1].append(value_812)
                                                                    value_813 = local_t2p_l104_7e36effbcb_644.get()
                                                                    _stmt_stack[-1].append(value_813)
                                                                    value_814 = _Cell(value_813)
                                                                    _stmt_stack[-1].append(value_814)
                                                                    value_815 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_814)
                                                                    _stmt_stack[-1].append(value_815)
                                                                    value_816 = _Cell(value_815)
                                                                    _stmt_stack[-1].append(value_816)
                                                                    value_817 = _roots.keep(_Vector([value_810, value_812, value_816], 3))
                                                                    local_t2p_l121_e79894b9e9_817 = _roots.bind(_Cell(value_817))
                                                                value_819 = _roots.keep(local_t2p_l121_e79894b9e9_817)
                                                                value_820 = value_819
                                                            value_821 = _Cell(value_820)
                                                            _stmt_stack[-1].append(value_821)
                                                            value_822 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_802, value_804, value_806, value_821)
                                                            _stmt_stack[-1].append(value_822)
                                                            value_823 = value_822
                                            value_635()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_824():
                                                nonlocal local_t2p_l102_cfdbf1cea5_628
                                                _stmt_stack.append([])
                                                try:
                                                    value_825 = local_t2p_l101_11840e347f_623.get()
                                                    _stmt_stack[-1].append(value_825)
                                                    value_826 = _Cell(value_825)
                                                    _stmt_stack[-1].append(value_826)
                                                    value_827 = local_t2p_l102_cfdbf1cea5_628
                                                    value_828 = value_827 + 1.0
                                                    value_829 = _Cell(value_828)
                                                    _stmt_stack[-1].append(value_829)
                                                    value_830 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_826, value_829)
                                                    local_t2p_l102_cfdbf1cea5_628 = value_830
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_824()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_631:
                                if value_631.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l122_6062ad4e09_830 = _roots.bind(_Cell(value_631.value))
                                        with _roots.heap.statement_context:
                                            value_832 = None
                                            try:
                                                try:
                                                    def value_834():
                                                        nonlocal local_t2p_l102_cfdbf1cea5_628
                                                        with _roots.heap.statement_context:
                                                            value_835 = local_t2p_l101_11840e347f_623.get()
                                                            _stmt_stack[-1].append(value_835)
                                                            value_836 = _Cell(value_835)
                                                            _stmt_stack[-1].append(value_836)
                                                            value_837 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_836)
                                                    value_834()
                                                except _Thrown as value_833:
                                                    if value_833.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l123_b768544202_837 = _roots.bind(_Cell(value_833.value))
                                                    else:
                                                        raise
                                            except BaseException as value_833:
                                                value_832 = value_833
                                            if not isinstance(value_832, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_832):
                                                        pass
                                                except BaseException as value_833:
                                                    value_832 = value_833
                                            if value_832 is not None:
                                                raise value_832
                                        _stmt_stack.append([])
                                        try:
                                            value_839 = local_t2p_l122_6062ad4e09_830.get()
                                            _stmt_stack[-1].append(value_839)
                                            raise _Thrown("_exception_e18b50ad06c684", value_839, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_631:
                            value_630 = value_631
                        if not isinstance(value_630, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_630):
                                    _stmt_stack.append([])
                                    try:
                                        value_840 = local_t2p_l101_11840e347f_623.get()
                                        _stmt_stack[-1].append(value_840)
                                        value_841 = _Cell(value_840)
                                        _stmt_stack[-1].append(value_841)
                                        value_842 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_841)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_631:
                                value_630 = value_631
                        if value_630 is not None:
                            raise value_630
            _stmt_stack.append([])
            try:
                value_843 = local_t2p_l44_98e87f3811_31.get()
                _stmt_stack[-1].append(value_843)
                value_844 = _Cell(value_843)
                _stmt_stack[-1].append(value_844)
                value_845 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_844)
                _stmt_stack[-1].append(value_845)
                raise _Return(value_845)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_846 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_846)
                raise _Return(value_846)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf(state, local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, local_t2p_l470_0dc2b312c2_4, local_t2p_l471_c83676c4ec_5, local_t2p_l472_0e053d156a_6):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf, unit_613f6f1db720, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_a as unit_613f6f1db720
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf = True
    with state._heap.frame(state, (local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, local_t2p_l470_0dc2b312c2_4, local_t2p_l471_c83676c4ec_5, local_t2p_l472_0e053d156a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l466_b2a921a891_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l467_77efe3b9a4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l468_2160f67ed6_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l472_0e053d156a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l469_aa49a37ac2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l470_0dc2b312c2_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l472_0e053d156a_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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
