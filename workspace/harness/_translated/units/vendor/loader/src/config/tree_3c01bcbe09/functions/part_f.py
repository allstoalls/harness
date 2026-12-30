# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f = False
def fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3):
    "Generated function: fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f"
    global _linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f, unit_232313f05355, unit_4389df72674e, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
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
        _linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("tree")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l45_43479e4ff3_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("result")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l46_1d7e83e9bb_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("group")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l47_e24738c294_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l44_98e87f3811_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("parent")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l48_6e13c3f6c3_22 = value_22
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l45_43479e4ff3_7.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l48_6e13c3f6c3_22
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("tree")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l46_1d7e83e9bb_11.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = local_t2p_l44_98e87f3811_3.get()
                        value_35 = _Cell(value_34)
                        value_36 = _Vector([value_35], 1)
                        local_t2p_l49_dfa465f779_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l49_dfa465f779_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l47_e24738c294_15.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l44_98e87f3811_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("subgroup")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_52 = local_t2p_l47_e24738c294_15.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l50_a93244f920_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l50_a93244f920_54
                    value_57 = value_56.tag
                    value_58 = value_57 == 0
                    value_59 = value_58
                    if not value_58:
                        value_60 = local_t2p_l50_a93244f920_54
                        value_61 = value_60.tag
                        value_62 = value_61 == 1
                        value_59 = value_62
                    if value_59:
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_64)
                        value_63 = value_64
                    else:
                        value_65 = local_t2p_l50_a93244f920_54
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("tree")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_63 = value_68
                    value_69 = _roots.keep(value_63)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l45_43479e4ff3_7.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_70, value_74)
                value_76 = not (value_75)
                value_77 = value_76
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l46_1d7e83e9bb_11.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        raise _Return(value_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l47_e24738c294_15.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("data")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_90)
                        _stmt_stack[-1].append(value_91)
                        local_t2p_l51_495981ac44_91 = _roots.bind(_Cell(value_91))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l51_495981ac44_91.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(0.0)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_94, value_95)
                        local_t2p_l52_4223434bf1_96 = value_96
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_100 = local_t2p_l52_4223434bf1_96
                                            value_101 = value_100 >= 0.0
                                            value_102 = value_101
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_102:
                                            break
                                        try:
                                            def value_103():
                                                nonlocal local_t2p_l52_4223434bf1_96
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_104 = local_t2p_l51_495981ac44_91.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = local_t2p_l52_4223434bf1_96
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_105, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l53_5fc9cb59f5_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("member")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l54_0591951947_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l54_0591951947_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l54_0591951947_112
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = local_t2p_l45_43479e4ff3_7.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = _Cell("store")
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = local_t2p_l53_5fc9cb59f5_108
                                                        value_124 = _Cell(value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = _Cell("id")
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_122, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_129)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_131 = local_t2p_l54_0591951947_112
                                                                value_132 = _Cell(value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                local_t2p_l55_88de113ff7_133 = value_133
                                                                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_133)
                                                            value_135 = local_t2p_l55_88de113ff7_133
                                                            value_136 = value_135.tag
                                                            value_137 = value_136 == 0
                                                            value_138 = value_137
                                                            if not value_137:
                                                                value_139 = local_t2p_l55_88de113ff7_133
                                                                value_140 = value_139.tag
                                                                value_141 = value_140 == 1
                                                                value_138 = value_141
                                                            if value_138:
                                                                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_143)
                                                                value_142 = value_143
                                                            else:
                                                                value_144 = local_t2p_l55_88de113ff7_133
                                                                value_145 = _Cell(value_144)
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _Cell("parent")
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_142 = value_147
                                                            value_148 = _roots.keep(value_142)
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = local_t2p_l47_e24738c294_15.get()
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = _Cell(value_150)
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = _Cell(value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_149, value_153)
                                                        value_155 = value_154
                                                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_155,))
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _Cell(value_156)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_157)
                                                        if value_158:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_159 = local_t2p_l46_1d7e83e9bb_11.get()
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = _Cell(value_159)
                                                                        _stmt_stack[-1].append(value_160)
                                                                        value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160)
                                                                        _stmt_stack[-1].append(value_161)
                                                                        local_t2p_l56_3eec12e389_161 = value_161
                                                                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_161)
                                                                    with _roots.heap.statement_context:
                                                                        value_163 = local_t2p_l56_3eec12e389_161
                                                                        value_164 = _Cell(value_163)
                                                                        _stmt_stack[-1].append(value_164)
                                                                        value_165 = "push"
                                                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                                                        _stmt_stack[-1].append(value_166)
                                                                        value_167 = _Cell(value_166)
                                                                        _stmt_stack[-1].append(value_167)
                                                                        value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_164, value_167)
                                                                        _stmt_stack[-1].append(value_168)
                                                                        local_t2p_l57_b6d032597d_168 = value_168
                                                                        _roots.scopes[-1].append(local_t2p_l57_b6d032597d_168)
                                                                    with _roots.heap.statement_context:
                                                                        value_170 = local_t2p_l56_3eec12e389_161
                                                                        value_171 = _Cell(value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = local_t2p_l57_b6d032597d_168
                                                                        value_173 = _Cell(value_172)
                                                                        _stmt_stack[-1].append(value_173)
                                                                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_171, value_173)
                                                                        _stmt_stack[-1].append(value_174)
                                                                        local_t2p_l58_6c79e4146d_174 = value_174
                                                                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_174)
                                                                    value_176 = local_t2p_l58_6c79e4146d_174
                                                                    value_177 = _Cell(value_176)
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = local_t2p_l56_3eec12e389_161
                                                                    value_179 = _Cell(value_178)
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = local_t2p_l57_b6d032597d_168
                                                                    value_181 = _Cell(value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_182 = _Vector([], 0)
                                                                            local_t2p_l59_1390630493_182 = _roots.bind(_Cell(value_182))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_184 = _roots.keep(local_t2p_l59_1390630493_182)
                                                                            value_185 = _Cell(value_184)
                                                                            _stmt_stack[-1].append(value_185)
                                                                            value_186 = _Cell("vendor_loader_src_config_tree_ts:2595")
                                                                            _stmt_stack[-1].append(value_186)
                                                                            value_187 = _Cell("members")
                                                                            _stmt_stack[-1].append(value_187)
                                                                            value_188 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_188)
                                                                            value_189 = _Cell("")
                                                                            _stmt_stack[-1].append(value_189)
                                                                            value_190 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_190)
                                                                            value_191 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_191)
                                                                            def value_192():
                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                    return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                def clone():
                                                                                    return value_192()
                                                                                return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659), (state, ))
                                                                            value_193 = _roots.keep(value_192())
                                                                            value_194 = _Cell(value_193)
                                                                            _stmt_stack[-1].append(value_194)
                                                                            value_195 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_186, value_187, value_188, value_189, value_190, value_191, value_194)
                                                                            _stmt_stack[-1].append(value_195)
                                                                            value_196 = _Cell(value_195)
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_197)
                                                                            value_198 = _Cell(value_197)
                                                                            _stmt_stack[-1].append(value_198)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_199 = local_t2p_l54_0591951947_112
                                                                                    value_200 = _Cell(value_199)
                                                                                    _stmt_stack[-1].append(value_200)
                                                                                    value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                                                                                    _stmt_stack[-1].append(value_201)
                                                                                    value_202 = _Cell(value_201)
                                                                                    _stmt_stack[-1].append(value_202)
                                                                                    value_203 = _roots.keep(_Vector([value_202], 1))
                                                                                    local_t2p_l60_9f8a8b22eb_203 = _roots.bind(_Cell(value_203))
                                                                                value_205 = _roots.keep(local_t2p_l60_9f8a8b22eb_203)
                                                                                value_206 = value_205
                                                                            value_207 = _Cell(value_206)
                                                                            _stmt_stack[-1].append(value_207)
                                                                            value_208 = _Cell("members")
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_196, value_198, value_207, value_208, value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_185, value_211)
                                                                        value_213 = _roots.keep(local_t2p_l59_1390630493_182)
                                                                        value_214 = value_213
                                                                    value_215 = _Cell(value_214)
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_177, value_179, value_181, value_215)
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = value_216
                                                        else:
                                                            pass
                                            value_103()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_218():
                                                nonlocal local_t2p_l52_4223434bf1_96
                                                _stmt_stack.append([])
                                                try:
                                                    value_219 = local_t2p_l51_495981ac44_91.get()
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = local_t2p_l52_4223434bf1_96
                                                    value_222 = value_221 + 1.0
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_220, value_223)
                                                    local_t2p_l52_4223434bf1_96 = value_224
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_218()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_99:
                                if value_99.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l61_2f58a2b6a6_224 = _roots.bind(_Cell(value_99.value))
                                        with _roots.heap.statement_context:
                                            value_226 = None
                                            try:
                                                try:
                                                    def value_228():
                                                        nonlocal local_t2p_l52_4223434bf1_96
                                                        with _roots.heap.statement_context:
                                                            value_229 = local_t2p_l51_495981ac44_91.get()
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_230)
                                                    value_228()
                                                except _Thrown as value_227:
                                                    if value_227.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l62_b3013a9588_231 = _roots.bind(_Cell(value_227.value))
                                                    else:
                                                        raise
                                            except BaseException as value_227:
                                                value_226 = value_227
                                            if not isinstance(value_226, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_226):
                                                        pass
                                                except BaseException as value_227:
                                                    value_226 = value_227
                                            if value_226 is not None:
                                                raise value_226
                                        _stmt_stack.append([])
                                        try:
                                            value_233 = local_t2p_l61_2f58a2b6a6_224.get()
                                            _stmt_stack[-1].append(value_233)
                                            raise _Thrown("_exception_e18b50ad06c684", value_233, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_99:
                            value_98 = value_99
                        if not isinstance(value_98, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_98):
                                    _stmt_stack.append([])
                                    try:
                                        value_234 = local_t2p_l51_495981ac44_91.get()
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = _Cell(value_234)
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_235)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_99:
                                value_98 = value_99
                        if value_98 is not None:
                            raise value_98
            _stmt_stack.append([])
            try:
                value_237 = local_t2p_l46_1d7e83e9bb_11.get()
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238)
                _stmt_stack[-1].append(value_239)
                raise _Return(value_239)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_240)
                raise _Return(value_240)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f(state) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f, unit_015e0cf98f5c, unit_02e8c38ac988, unit_1aaeea0ca1e1, unit_232313f05355, unit_3828966b44ff, unit_3839177a7474, unit_4389df72674e, unit_4ff413ae5149, unit_51fda80c043a, unit_76d469c7caf5, unit_7b3fe7ddb961, unit_940be905919c, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b3bec980459e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ebc3f4144a38, unit_f30d94d6f390, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_tree_ts_driveLe_7b0bf06918.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("/^[A-Za-z]:[\\\\/]/")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("ModuleNotFoundError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l63_db453540ac_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Error")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l64_adcd6ff785_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("ModuleNotFoundError")
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l63_db453540ac_11
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l64_adcd6ff785_15
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                value_25 = capture1.get()
                                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                                value_27 = _Cell(value_26)
                                return value_22(value_24, value_27)
                            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af), (state, capture0, capture1,))
                        value_28 = _roots.keep(value_22(value_19, value_21))
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l64_adcd6ff785_15
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_17, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l65_f9c133897b_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l65_f9c133897b_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("prototype")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l66_5e235f308e_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l63_db453540ac_11
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l65_f9c133897b_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = local_t2p_l65_f9c133897b_32
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = state.global_vendor_loader_src_config_tree_ts_EntryTr_9c76d05a2c.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = _Cell("EntryTree")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l67_c324e1f797_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l68_7c1e8a52bd_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_54)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = _Cell("EntryTree")
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l67_c324e1f797_52
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0):
                            def invoke(argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _Cell(value_60)
                                return value_59(value_61)
                            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc), (state, capture0,))
                        value_62 = _roots.keep(value_59(value_58))
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l68_7c1e8a52bd_54
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_56, value_63, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l69_b7c6e616fa_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l69_b7c6e616fa_66
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("prototype")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l70_df915044d4_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l70_df915044d4_71
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("context")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("")
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l67_c324e1f797_52
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        def value_79(capture0):
                            def invoke(argument1, argument2):
                                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_80 = capture0.get()
                                value_81 = _Cell(value_80)
                                return value_79(value_81)
                            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc), (state, capture0,))
                        value_82 = _roots.keep(value_79(value_78))
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_76, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(False)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_74, value_75, value_85, value_87, value_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l70_df915044d4_71
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("entries")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("entries")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(0.0)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("")
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l67_c324e1f797_52
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        def value_98(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_99 = capture0.get()
                                value_100 = _Cell(value_99)
                                return value_98(value_100)
                            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec), (state, capture0,))
                        value_101 = _roots.keep(value_98(value_97))
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e(state, value_93, value_94, value_95, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_91, value_92, value_104)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l70_df915044d4_71
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("getTasks")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("getTasks")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(0.0)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l67_c324e1f797_52
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        def value_113(capture0):
                            def invoke(argument1, argument2):
                                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_114 = capture0.get()
                                value_115 = _Cell(value_114)
                                return value_113(value_115)
                            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e), (state, capture0,))
                        value_116 = _roots.keep(value_113(value_112))
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_109, value_110, value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_107, value_108, value_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l70_df915044d4_71
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("await")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("await")
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(0.0)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l67_c324e1f797_52
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        def value_128(capture0):
                            def invoke(argument1, argument2):
                                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_129 = capture0.get()
                                value_130 = _Cell(value_129)
                                return value_128(value_130)
                            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93), (state, capture0,))
                        value_131 = _roots.keep(value_128(value_127))
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_124, value_125, value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_122, value_123, value_134)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l70_df915044d4_71
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("ensureId")
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("ensureId")
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(1.0)
                        _stmt_stack[-1].append(value_140)
                        value_141 = local_t2p_l67_c324e1f797_52
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        def value_143(capture0):
                            def invoke(argument1, argument2):
                                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_144 = capture0.get()
                                value_145 = _Cell(value_144)
                                return value_143(value_145)
                            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c), (state, capture0,))
                        value_146 = _roots.keep(value_143(value_142))
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_139, value_140, value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_137, value_138, value_149)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l70_df915044d4_71
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("resolve")
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell("resolve")
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(1.0)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l67_c324e1f797_52
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        def value_158(capture0):
                            def invoke(argument1, argument2):
                                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_159 = capture0.get()
                                value_160 = _Cell(value_159)
                                return value_158(value_160)
                            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1), (state, capture0,))
                        value_161 = _roots.keep(value_158(value_157))
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_154, value_155, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_152, value_153, value_164)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_166 = local_t2p_l70_df915044d4_71
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("resolveGroup")
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("resolveGroup")
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(1.0)
                        _stmt_stack[-1].append(value_170)
                        value_171 = local_t2p_l67_c324e1f797_52
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        def value_173(capture0):
                            def invoke(argument1, argument2):
                                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_174 = capture0.get()
                                value_175 = _Cell(value_174)
                                return value_173(value_175)
                            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a), (state, capture0,))
                        value_176 = _roots.keep(value_173(value_172))
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_169, value_170, value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_167, value_168, value_179)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_181 = local_t2p_l70_df915044d4_71
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell("create")
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("create")
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(1.0)
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l67_c324e1f797_52
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        def value_188(capture0):
                            def invoke(argument1, argument2):
                                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_189 = capture0.get()
                                value_190 = _Cell(value_189)
                                return value_188(value_190)
                            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec), (state, capture0,))
                        value_191 = _roots.keep(value_188(value_187))
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_184, value_185, value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_182, value_183, value_194)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l70_df915044d4_71
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("remove")
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("remove")
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(1.0)
                        _stmt_stack[-1].append(value_200)
                        value_201 = local_t2p_l67_c324e1f797_52
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        def value_203(capture0):
                            def invoke(argument1, argument2):
                                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_204 = capture0.get()
                                value_205 = _Cell(value_204)
                                return value_203(value_205)
                            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd), (state, capture0,))
                        value_206 = _roots.keep(value_203(value_202))
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_199, value_200, value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_197, value_198, value_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_211 = local_t2p_l70_df915044d4_71
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell("update")
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("update")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(4.0)
                        _stmt_stack[-1].append(value_215)
                        value_216 = local_t2p_l67_c324e1f797_52
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        def value_218(capture0):
                            def invoke(argument1, argument2):
                                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_219 = capture0.get()
                                value_220 = _Cell(value_219)
                                return value_218(value_220)
                            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73), (state, capture0,))
                        value_221 = _roots.keep(value_218(value_217))
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_214, value_215, value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_212, value_213, value_224)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_226 = local_t2p_l70_df915044d4_71
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell("import")
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell("import")
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(2.0)
                        _stmt_stack[-1].append(value_230)
                        value_231 = local_t2p_l67_c324e1f797_52
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        def value_233(capture0):
                            def invoke(argument1, argument2):
                                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_234 = capture0.get()
                                value_235 = _Cell(value_234)
                                return value_233(value_235)
                            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d), (state, capture0,))
                        value_236 = _roots.keep(value_233(value_232))
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_229, value_230, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_227, value_228, value_239)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l70_df915044d4_71
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell("getLocation")
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("getLocation")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(2.0)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l67_c324e1f797_52
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        def value_248(capture0):
                            def invoke(argument1, argument2):
                                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_249 = capture0.get()
                                value_250 = _Cell(value_249)
                                return value_248(value_250)
                            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844), (state, capture0,))
                        value_251 = _roots.keep(value_248(value_247))
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_244, value_245, value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_242, value_243, value_254)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l67_c324e1f797_52
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = local_t2p_l69_b7c6e616fa_66
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_257, value_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_261 = local_t2p_l69_b7c6e616fa_66
                                local_t2p_l71_410ee583b3_261 = value_261
                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_261)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_263 = local_t2p_l69_b7c6e616fa_66
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = _Cell("sep")
                                _stmt_stack[-1].append(value_265)
                                value_266 = ":"
                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_264, value_265, value_268)
                            except (_Return, _Thrown) as _stmt_error:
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
                    value_270 = local_t2p_l69_b7c6e616fa_66
                    value_271 = value_270
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_272)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861 = False
def fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3, local_t2p_l147_f90dc91665_4):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861 = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3, local_t2p_l147_f90dc91665_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l147_f90dc91665_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("_initTask")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l148_6d4368a803_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l148_6d4368a803_9
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                    if value_13:
                        value_15 = local_t2p_l148_6d4368a803_9
                        value_14 = value_15
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l147_f90dc91665_4.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("fiber")
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                                _stmt_stack[-1].append(value_19)
                                local_t2p_l149_a3697c3e83_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_19)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = local_t2p_l149_a3697c3e83_19
                            value_22 = value_21.tag
                            value_23 = value_22 == 0
                            value_24 = value_23
                            if not value_23:
                                value_25 = local_t2p_l149_a3697c3e83_19
                                value_26 = value_25.tag
                                value_27 = value_26 == 1
                                value_24 = value_27
                            if value_24:
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_29)
                                value_28 = value_29
                            else:
                                value_30 = local_t2p_l149_a3697c3e83_19
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell("inertia")
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_28 = value_33
                            value_34 = _roots.keep(value_28)
                        value_14 = value_34
                    value_35 = _roots.keep(value_14)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c = True
    with state._heap.frame(state, (local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l204_5d2babe075_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l203_4e0e49947a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d(state, local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d, unit_4389df72674e, unit_978244ecfe9e, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d = True
    with state._heap.frame(state, (local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l308_3e54626ab3_1.get()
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
                        value_8 = local_t2p_l308_3e54626ab3_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l307_165bfd6498_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d), (state, capture0,))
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
                        value_18 = local_t2p_l308_3e54626ab3_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l307_165bfd6498_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663, unit_0562ff66fac8, unit_232313f05355, unit_5f1acd6a945c, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f0ba9b9a908a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663 = True
    with state._heap.frame(state, (local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l314_1c638b37ab_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("validateOptions")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("validateOptions")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l314_1c638b37ab_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("options_5465")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l313_f74b5ddcdd_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("EntryTree")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("sep")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = True
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(_Vector([value_17, value_25, value_28], 3))
                        local_t2p_l315_124c45f2b1_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l315_124c45f2b1_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("validateOptions")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l314_1c638b37ab_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0):
                    def invoke(argument1):
                        return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7(state, capture0, _Cell(argument1))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        return value_43(value_45)
                    return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7), (state, capture0,))
                value_46 = _roots.keep(value_43(value_42))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_47)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7, unit_1aaeea0ca1e1, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7 = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l421_8683cd7679_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("member_7278")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("subgroup")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l422_e0d8907585_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l422_e0d8907585_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = "tree"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        local_t2p_l423_fc274b76e1_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l421_8683cd7679_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("target_6693")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("tree")
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l424_7b20a309d4_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l422_e0d8907585_9
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l423_fc274b76e1_12
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l424_7b20a309d4_20
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_23, value_25, value_27, value_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = local_t2p_l424_7b20a309d4_20
                        value_31 = value_30
                    value_32 = _roots.keep(value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l421_8683cd7679_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l420_2323411c5e_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875(state, capture0, _Cell(argument1))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        return value_37(value_39)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875), (state, capture0,))
                value_40 = _roots.keep(value_37(value_36))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_41)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41 = True
    with state._heap.frame(state, (local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l438_aa2616c465_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l437_889804e607_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80, unit_4ff413ae5149, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80 = True
    with state._heap.frame(state, (local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l477_c38470c0d3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l477_c38470c0d3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("target_6693")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("tree")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("store")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l477_c38470c0d3_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("id_6850")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l477_c38470c0d3_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l476_ffeb3cef7b_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0):
                    def invoke(argument1):
                        return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2(state, capture0, _Cell(argument1))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        return value_28(value_30)
                    return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2), (state, capture0,))
                value_31 = _roots.keep(value_28(value_27))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607(state, local_t2p_l542_38d677de85_0, local_t2p_l543_2f6cc98940_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607 = True
    with state._heap.frame(state, (local_t2p_l542_38d677de85_0, local_t2p_l543_2f6cc98940_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l543_2f6cc98940_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("legacy_6464")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l543_2f6cc98940_1.get()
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
                value_11 = local_t2p_l543_2f6cc98940_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l542_38d677de85_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e(state, local_t2p_l567_87123bd059_0, local_t2p_l568_4d938ee070_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e, unit_4ff413ae5149, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e = True
    with state._heap.frame(state, (local_t2p_l567_87123bd059_0, local_t2p_l568_4d938ee070_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l568_4d938ee070_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l568_4d938ee070_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:6342:6364:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l568_4d938ee070_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l567_87123bd059_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c(state, local_t2p_l573_faea95a5e7_0, local_t2p_l574_0796ad2be3_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c, unit_015e0cf98f5c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c = True
    with state._heap.frame(state, (local_t2p_l573_faea95a5e7_0, local_t2p_l574_0796ad2be3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l574_0796ad2be3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("id_6286")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l574_0796ad2be3_1.get()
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
                value_11 = local_t2p_l574_0796ad2be3_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l573_faea95a5e7_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b(state, local_t2p_l736_ceda6febf0_0, local_t2p_l737_ae3796d40f_1, local_t2p_l738_fd51c84d26_2, local_t2p_l739_4aee615c49_3, local_t2p_l740_230f100a43_4, local_t2p_l741_e8080ec6eb_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b = True
    with state._heap.frame(state, (local_t2p_l736_ceda6febf0_0, local_t2p_l737_ae3796d40f_1, local_t2p_l738_fd51c84d26_2, local_t2p_l739_4aee615c49_3, local_t2p_l740_230f100a43_4, local_t2p_l741_e8080ec6eb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l741_e8080ec6eb_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l736_ceda6febf0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l737_ae3796d40f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l738_fd51c84d26_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l739_4aee615c49_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l740_230f100a43_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture3.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture4.get()
                        value_30 = _Cell(value_29)
                        return value_19(value_22, value_24, value_26, value_28, value_30)
                    return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380), (state, capture0, capture1, capture2, capture3, capture4,))
                value_31 = _roots.keep(value_19(value_10, value_12, value_14, value_16, value_18))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc = False
def fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc(state, local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc, unit_c5fed1039dd5, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc = True
    with state._heap.frame(state, (local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l982_9f3ce3e41f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l983_a39571ced0_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l984_4cbc439eff_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l985_b7ab385b8e_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3(state, value_6, value_8, value_13, value_15)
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
