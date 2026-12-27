# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_method_8551____8c42a1f3ca = False
def fn_resource_0_mjs_t2p_method_8551____8c42a1f3ca(state, local_t2p_l1114_b0fac9944d_0, local_t2p_l1115_dbd1b89ee8_1, local_t2p_l1116_2736728410_2, local_t2p_l1117_af23be2dfd_3, local_t2p_l1118_aebb9bd0d5_4):
    "Generated function: fn_resource_0_mjs_t2p_method_8551____8c42a1f3ca"
    global _linked_fn_resource_0_mjs_t2p_method_8551____8c42a1f3ca, unit_05b0e11c6767, unit_2a4ff9200202, unit_2d3b924127bd, unit_36522bb3f655, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_8551____8c42a1f3ca:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_8551____8c42a1f3ca = True
    with state._heap.frame(state, (local_t2p_l1114_b0fac9944d_0, local_t2p_l1115_dbd1b89ee8_1, local_t2p_l1116_2736728410_2, local_t2p_l1117_af23be2dfd_3, local_t2p_l1118_aebb9bd0d5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1119_a7f4635d43_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1119_a7f4635d43_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("buildFactory")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1120_c39107b961_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1120_c39107b961_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("slots")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1121_bb05cbfa67_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1121_bb05cbfa67_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("factories")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1122_b3c1f89f72_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1122_b3c1f89f72_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1119_a7f4635d43_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("(name,seen)=>{const record=this.records.get(name);if(record?.spec===void 0||seen.has(name))return void 0;const branch=new Set(seen);branch.add(name);const active=new Set(this.entriesOfSlot(name));const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===name).flatMap(([child])=>{const node=buildSlot(child,branch);return node===void 0?[]:[node]});return{type:`slot`,name,kind:record.spec.kind,scope:record.spec.scope,...record.declaredBy===void 0?{}:{declaredBy:record.declaredBy},occupants:record.entries.map(entry=>({...entry.registrant===void 0?{}:{registrant:entry.registrant},...entry.options.key===void 0?{}:{key:entry.options.key},...entry.options.id===void 0?{}:{id:entry.options.id},...entry.options.order===void 0?{}:{order:entry.options.order},priority:entry.options.priority??0,active:active.has(entry)})),children}}")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1114_b0fac9944d_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1117_af23be2dfd_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1119_a7f4635d43_8
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_8582____1ad7560f04(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _storage._copy_1aae260824799b(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        return value_35(value_37, value_40, value_42)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_8582____1ad7560f04, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_8582____1ad7560f04), (state, capture0, capture1, capture2,))
                value_43 = _roots.keep(value_35(value_30, value_32, value_34))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_24, value_25, value_26, value_27, value_28, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l1120_c39107b961_12
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("buildFactory")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(1.0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("name=>{const definition=this.factories.get(name)?.definition;if(definition===void 0)return void 0;const nodeName=`factory:${name}`;const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===nodeName).flatMap(([child])=>{const node=buildSlot(child,new Set([nodeName]));return node===void 0?[]:[node]});return{type:`factory`,name,scope:definition.scope,...definition.registrant===void 0?{}:{registrant:definition.registrant},children}}")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l1114_b0fac9944d_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l1117_af23be2dfd_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1119_a7f4635d43_8
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_9483____6541187445(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _storage._copy_1aae260824799b(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        return value_61(value_63, value_66, value_68)
                    return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_9483____6541187445, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_9483____6541187445), (state, capture0, capture1, capture2,))
                value_69 = _roots.keep(value_61(value_56, value_58, value_60))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_50, value_51, value_52, value_53, value_54, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l1118_aebb9bd0d5_4.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    try:
                        value_76 = 0.0
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_76,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_75, value_80)
                value_82 = not (value_81)
                value_83 = value_82
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_85)
                if value_86:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("node")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(False)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_87, value_88)
                            _stmt_stack[-1].append(value_89)
                            local_t2p_l1123_ac5b5e871f_89 = value_89
                            _roots.scopes[-1].append(local_t2p_l1123_ac5b5e871f_89)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_91 = local_t2p_l1123_ac5b5e871f_89
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            with _roots.heap.scope_context:
                                try:
                                    value_93 = local_t2p_l1118_aebb9bd0d5_4.get()
                                    local_t2p_l1124_23445257a5_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l1124_23445257a5_93)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l1124_23445257a5_93
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "startsWith"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l1125_d5b13939e9_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l1125_d5b13939e9_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l1124_23445257a5_93
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l1125_d5b13939e9_100
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_103, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    local_t2p_l1126_0bb08889cf_106 = value_106
                                    _roots.scopes[-1].append(local_t2p_l1126_0bb08889cf_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = local_t2p_l1126_0bb08889cf_106
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l1124_23445257a5_93
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l1125_d5b13939e9_100
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_114 = "factory:"
                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_114,))
                                        value_116 = _Cell(value_115)
                                        value_117 = _Vector([value_116], 1)
                                        local_t2p_l1127_4f25995696_117 = _roots.bind(_Cell(value_117))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_119 = _roots.keep(local_t2p_l1127_4f25995696_117)
                                    value_120 = value_119
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_109, value_111, value_113, value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = value_122
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_124)
                            if value_125:
                                value_127 = local_t2p_l1120_c39107b961_12
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_133():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_134 = local_t2p_l1118_aebb9bd0d5_4.get()
                                                    local_t2p_l1128_a1f5f07b7e_134 = value_134
                                                    _roots.scopes[-1].append(local_t2p_l1128_a1f5f07b7e_134)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_136 = local_t2p_l1128_a1f5f07b7e_134
                                                    value_137 = _Cell(value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = "slice"
                                                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_138,))
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_137, value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    local_t2p_l1129_24b8944fa4_141 = value_141
                                                    _roots.scopes[-1].append(local_t2p_l1129_24b8944fa4_141)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_143 = local_t2p_l1128_a1f5f07b7e_134
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = local_t2p_l1129_24b8944fa4_141
                                                    value_146 = _Cell(value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_144, value_146)
                                                    _stmt_stack[-1].append(value_147)
                                                    local_t2p_l1130_1245eab668_147 = value_147
                                                    _roots.scopes[-1].append(local_t2p_l1130_1245eab668_147)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_149 = local_t2p_l1130_1245eab668_147
                                                value_150 = _Cell(value_149)
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = local_t2p_l1128_a1f5f07b7e_134
                                                value_152 = _Cell(value_151)
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = local_t2p_l1129_24b8944fa4_141
                                                value_154 = _Cell(value_153)
                                                _stmt_stack[-1].append(value_154)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_155 = 8.0
                                                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_155,))
                                                        value_157 = _Cell(value_156)
                                                        value_158 = _Vector([value_157], 1)
                                                        local_t2p_l1131_ecf8788dfa_158 = _roots.bind(_Cell(value_158))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_160 = _roots.keep(local_t2p_l1131_ecf8788dfa_158)
                                                    value_161 = value_160
                                                value_162 = _Cell(value_161)
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_150, value_152, value_154, value_162)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = value_163
                                            return value_164
                                        value_165 = _roots.keep(value_133())
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _roots.keep(_Vector([value_166], 1))
                                        local_t2p_l1132_4570ac54ee_167 = _roots.bind(_Cell(value_167))
                                    value_169 = _roots.keep(local_t2p_l1132_4570ac54ee_167)
                                    value_170 = value_169
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("buildFactory")
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(True)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_130, value_132, value_171, value_172, value_173)
                                _stmt_stack[-1].append(value_174)
                                value_126 = value_174
                            else:
                                value_175 = local_t2p_l1119_a7f4635d43_8
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l1118_aebb9bd0d5_4.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = _Cell("Set")
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(True)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_183, value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        def value_187():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_188 = _Vector([], 0)
                                                    local_t2p_l1133_0ef4a9882e_188 = _roots.bind(_Cell(value_188))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_190 = _roots.keep(local_t2p_l1133_0ef4a9882e_188)
                                                value_191 = value_190
                                            return value_191
                                        value_192 = _roots.keep(value_187())
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_186, value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _roots.keep(_Vector([value_182, value_195], 2))
                                        local_t2p_l1134_0760a10d62_196 = _roots.bind(_Cell(value_196))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_198 = _roots.keep(local_t2p_l1134_0760a10d62_196)
                                    value_199 = value_198
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell("buildSlot")
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(True)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_178, value_180, value_200, value_201, value_202)
                                _stmt_stack[-1].append(value_203)
                                value_126 = value_203
                            value_204 = _Cell(value_126)
                            _stmt_stack[-1].append(value_204)
                            value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_92, value_204)
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l1123_ac5b5e871f_89
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            with _roots.heap.scope_context:
                                try:
                                    value_210 = 0.0
                                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_210,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_212)
                                value_213 = value_212
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_209, value_214)
                            value_216 = value_215
                            value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_216,))
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_218)
                            if value_219:
                                with _roots.heap.scope_context:
                                    try:
                                        value_221 = _Vector([], 0)
                                        local_t2p_l1135_2adecf0759_221 = _roots.bind(_Cell(value_221))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_223 = _roots.keep(local_t2p_l1135_2adecf0759_221)
                                    value_224 = value_223
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_225)
                                _stmt_stack[-1].append(value_226)
                                value_220 = value_226
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_227 = local_t2p_l1123_ac5b5e871f_89
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _roots.keep(_Vector([value_230], 1))
                                        local_t2p_l1136_47c7ec5d96_231 = _roots.bind(_Cell(value_231))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_233 = _roots.keep(local_t2p_l1136_47c7ec5d96_231)
                                    value_234 = value_233
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_235)
                                _stmt_stack[-1].append(value_236)
                                value_220 = value_236
                            _roots.operands[0].append(value_220)
                            return value_220
                        except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_237 = local_t2p_l1121_bb05cbfa67_16
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_239 = _Vector([], 0)
                                        local_t2p_l1137_12b0df9f81_239 = _roots.bind(_Cell(value_239))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_241 = _roots.keep(local_t2p_l1137_12b0df9f81_239)
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        def value_243():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_244 = local_t2p_l1117_af23be2dfd_3.get()
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _Cell("records")
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_245, value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    local_t2p_l1138_803c20f5a9_247 = value_247
                                                    _roots.scopes[-1].append(local_t2p_l1138_803c20f5a9_247)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_249 = local_t2p_l1138_803c20f5a9_247
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = "entries"
                                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_251,))
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_250, value_253)
                                                    _stmt_stack[-1].append(value_254)
                                                    local_t2p_l1139_adc0719576_254 = value_254
                                                    _roots.scopes[-1].append(local_t2p_l1139_adc0719576_254)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_256 = local_t2p_l1138_803c20f5a9_247
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = local_t2p_l1139_adc0719576_254
                                                    value_259 = _Cell(value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_257, value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    local_t2p_l1140_d1dba124eb_260 = value_260
                                                    _roots.scopes[-1].append(local_t2p_l1140_d1dba124eb_260)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_262 = local_t2p_l1140_d1dba124eb_260
                                                value_263 = _Cell(value_262)
                                                _stmt_stack[-1].append(value_263)
                                                value_264 = local_t2p_l1138_803c20f5a9_247
                                                value_265 = _Cell(value_264)
                                                _stmt_stack[-1].append(value_265)
                                                value_266 = local_t2p_l1139_adc0719576_254
                                                value_267 = _Cell(value_266)
                                                _stmt_stack[-1].append(value_267)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_268 = _Vector([], 0)
                                                        local_t2p_l1141_7fa8b14fcb_268 = _roots.bind(_Cell(value_268))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_270 = _roots.keep(local_t2p_l1141_7fa8b14fcb_268)
                                                    value_271 = value_270
                                                value_272 = _Cell(value_271)
                                                _stmt_stack[-1].append(value_272)
                                                value_273 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_263, value_265, value_267, value_272)
                                                _stmt_stack[-1].append(value_273)
                                                value_274 = value_273
                                            return value_274
                                        value_275 = _roots.keep(value_243())
                                        value_276 = _Cell(value_275)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_242, value_276)
                                    value_278 = _roots.keep(local_t2p_l1137_12b0df9f81_239)
                                    value_279 = value_278
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_280)
                                _stmt_stack[-1].append(value_281)
                                local_t2p_l1142_1894439895_281 = value_281
                                _roots.scopes[-1].append(local_t2p_l1142_1894439895_281)
                            _stmt_stack.append([])
                            try:
                                value_283 = local_t2p_l1142_1894439895_281
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = "filter"
                                value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_285,))
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_284, value_287)
                                _stmt_stack[-1].append(value_288)
                                local_t2p_l1143_8eebfb4069_288 = value_288
                                _roots.scopes[-1].append(local_t2p_l1143_8eebfb4069_288)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_290 = local_t2p_l1142_1894439895_281
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = local_t2p_l1143_8eebfb4069_288
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_291, value_293)
                                _stmt_stack[-1].append(value_294)
                                local_t2p_l1144_c87b11c899_294 = value_294
                                _roots.scopes[-1].append(local_t2p_l1144_c87b11c899_294)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_296 = local_t2p_l1144_c87b11c899_294
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = local_t2p_l1142_1894439895_281
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = local_t2p_l1143_8eebfb4069_288
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_302 = _Cell("")
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell("([,record])=>record.spec!==void 0&&record.parent===void 0")
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(False)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _Cell(True)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = local_t2p_l1114_b0fac9944d_0.get()
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    def value_309(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10155____faa13024f7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_310 = capture0.get()
                                            value_311 = _Cell(value_310)
                                            return value_309(value_311)
                                        return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10155____faa13024f7, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10155____faa13024f7), (state, capture0,))
                                    value_312 = _roots.keep(value_309(value_308))
                                    value_313 = _Cell(value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_302, value_303, value_304, value_305, value_306, value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell(value_314)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = _roots.keep(_Vector([value_315], 1))
                                    local_t2p_l1145_410750a4d8_316 = _roots.bind(_Cell(value_316))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_318 = _roots.keep(local_t2p_l1145_410750a4d8_316)
                                value_319 = value_318
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_297, value_299, value_301, value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = value_321
                        local_t2p_l1146_cfff42b6f7_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l1146_cfff42b6f7_322)
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l1146_cfff42b6f7_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = "flatMap"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_325, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l1147_0f0441cc3f_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l1147_0f0441cc3f_329)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_331 = local_t2p_l1146_cfff42b6f7_322
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l1147_0f0441cc3f_329
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_332, value_334)
                        _stmt_stack[-1].append(value_335)
                        local_t2p_l1148_47a2de92d5_335 = value_335
                        _roots.scopes[-1].append(local_t2p_l1148_47a2de92d5_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_337 = local_t2p_l1148_47a2de92d5_335
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l1146_cfff42b6f7_322
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l1147_0f0441cc3f_329
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_343 = _Cell("")
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(1.0)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell("([name])=>{const node=buildSlot(name,new Set);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_345)
                            value_346 = _Cell(False)
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(True)
                            _stmt_stack[-1].append(value_347)
                            value_348 = local_t2p_l1114_b0fac9944d_0.get()
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l1119_a7f4635d43_8
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            def value_352(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_10222____a29cb16df0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_353 = capture0.get()
                                    value_354 = _Cell(value_353)
                                    value_355 = capture1.get()
                                    value_356 = _Cell(value_355)
                                    return value_352(value_354, value_356)
                                return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_10222____a29cb16df0, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_10222____a29cb16df0), (state, capture0, capture1,))
                            value_357 = _roots.keep(value_352(value_349, value_351))
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_343, value_344, value_345, value_346, value_347, value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = _roots.keep(_Vector([value_360], 1))
                            local_t2p_l1149_9821e3a5c3_361 = _roots.bind(_Cell(value_361))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_363 = _roots.keep(local_t2p_l1149_9821e3a5c3_361)
                        value_364 = value_363
                    value_365 = _Cell(value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_338, value_340, value_342, value_365)
                    _stmt_stack[-1].append(value_366)
                    value_367 = value_366
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_238, value_368)
            _stmt_stack.append([])
            try:
                value_370 = local_t2p_l1122_b3c1f89f72_20
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_372 = _Vector([], 0)
                                local_t2p_l1150_5c304d2740_372 = _roots.bind(_Cell(value_372))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_374 = _roots.keep(local_t2p_l1150_5c304d2740_372)
                                value_375 = _Cell(value_374)
                                _stmt_stack[-1].append(value_375)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_376 = local_t2p_l1117_af23be2dfd_3.get()
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = _Cell(value_376)
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = _Cell("factories")
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_377, value_378)
                                        _stmt_stack[-1].append(value_379)
                                        local_t2p_l1151_df4acaaa09_379 = value_379
                                        _roots.scopes[-1].append(local_t2p_l1151_df4acaaa09_379)
                                    with _roots.heap.statement_context:
                                        value_381 = local_t2p_l1151_df4acaaa09_379
                                        value_382 = _Cell(value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = "keys"
                                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_383,))
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_382, value_385)
                                        _stmt_stack[-1].append(value_386)
                                        local_t2p_l1152_98e9b8f484_386 = value_386
                                        _roots.scopes[-1].append(local_t2p_l1152_98e9b8f484_386)
                                    with _roots.heap.statement_context:
                                        value_388 = local_t2p_l1151_df4acaaa09_379
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = local_t2p_l1152_98e9b8f484_386
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_389, value_391)
                                        _stmt_stack[-1].append(value_392)
                                        local_t2p_l1153_6cd3bb7472_392 = value_392
                                        _roots.scopes[-1].append(local_t2p_l1153_6cd3bb7472_392)
                                    value_394 = local_t2p_l1153_6cd3bb7472_392
                                    value_395 = _Cell(value_394)
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = local_t2p_l1151_df4acaaa09_379
                                    value_397 = _Cell(value_396)
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = local_t2p_l1152_98e9b8f484_386
                                    value_399 = _Cell(value_398)
                                    _stmt_stack[-1].append(value_399)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_400 = _Vector([], 0)
                                            local_t2p_l1154_e0e91b4285_400 = _roots.bind(_Cell(value_400))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_402 = _roots.keep(local_t2p_l1154_e0e91b4285_400)
                                        value_403 = value_402
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_395, value_397, value_399, value_404)
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = value_405
                                value_407 = _Cell(value_406)
                                _stmt_stack[-1].append(value_407)
                                value_408 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_375, value_407)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_409 = _roots.keep(local_t2p_l1150_5c304d2740_372)
                            value_410 = value_409
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_411)
                        _stmt_stack[-1].append(value_412)
                        local_t2p_l1155_4e1c5f6b6a_412 = value_412
                        _roots.scopes[-1].append(local_t2p_l1155_4e1c5f6b6a_412)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_414 = local_t2p_l1155_4e1c5f6b6a_412
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = "flatMap"
                        value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_416,))
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_415, value_418)
                        _stmt_stack[-1].append(value_419)
                        local_t2p_l1156_b2736ff5fa_419 = value_419
                        _roots.scopes[-1].append(local_t2p_l1156_b2736ff5fa_419)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_421 = local_t2p_l1155_4e1c5f6b6a_412
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = local_t2p_l1156_b2736ff5fa_419
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_422, value_424)
                        _stmt_stack[-1].append(value_425)
                        local_t2p_l1157_6c11c070c5_425 = value_425
                        _roots.scopes[-1].append(local_t2p_l1157_6c11c070c5_425)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_427 = local_t2p_l1157_6c11c070c5_425
                    value_428 = _Cell(value_427)
                    _stmt_stack[-1].append(value_428)
                    value_429 = local_t2p_l1155_4e1c5f6b6a_412
                    value_430 = _Cell(value_429)
                    _stmt_stack[-1].append(value_430)
                    value_431 = local_t2p_l1156_b2736ff5fa_419
                    value_432 = _Cell(value_431)
                    _stmt_stack[-1].append(value_432)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_433 = _Cell("")
                            _stmt_stack[-1].append(value_433)
                            value_434 = _Cell(1.0)
                            _stmt_stack[-1].append(value_434)
                            value_435 = _Cell("name=>{const node=buildFactory(name);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_435)
                            value_436 = _Cell(False)
                            _stmt_stack[-1].append(value_436)
                            value_437 = _Cell(True)
                            _stmt_stack[-1].append(value_437)
                            value_438 = local_t2p_l1114_b0fac9944d_0.get()
                            _stmt_stack[-1].append(value_438)
                            value_439 = _Cell(value_438)
                            _stmt_stack[-1].append(value_439)
                            value_440 = local_t2p_l1120_c39107b961_12
                            value_441 = _Cell(value_440)
                            _stmt_stack[-1].append(value_441)
                            def value_442(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10352____c19dcf586b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_443 = capture0.get()
                                    value_444 = _Cell(value_443)
                                    value_445 = capture1.get()
                                    value_446 = _Cell(value_445)
                                    return value_442(value_444, value_446)
                                return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10352____c19dcf586b, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10352____c19dcf586b), (state, capture0, capture1,))
                            value_447 = _roots.keep(value_442(value_439, value_441))
                            value_448 = _Cell(value_447)
                            _stmt_stack[-1].append(value_448)
                            value_449 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_433, value_434, value_435, value_436, value_437, value_448)
                            _stmt_stack[-1].append(value_449)
                            value_450 = _Cell(value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = _roots.keep(_Vector([value_450], 1))
                            local_t2p_l1158_8d21511e14_451 = _roots.bind(_Cell(value_451))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_453 = _roots.keep(local_t2p_l1158_8d21511e14_451)
                        value_454 = value_453
                    value_455 = _Cell(value_454)
                    _stmt_stack[-1].append(value_455)
                    value_456 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_428, value_430, value_432, value_455)
                    _stmt_stack[-1].append(value_456)
                    value_457 = value_456
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_371, value_458)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_460 = _Vector([], 0)
                        local_t2p_l1159_12f04476ea_460 = _roots.bind(_Cell(value_460))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_462 = _roots.keep(local_t2p_l1159_12f04476ea_460)
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = local_t2p_l1121_bb05cbfa67_16
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_463, value_467)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_469 = _roots.keep(local_t2p_l1159_12f04476ea_460)
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = local_t2p_l1122_b3c1f89f72_20
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        value_473 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_470, value_474)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_476 = _roots.keep(local_t2p_l1159_12f04476ea_460)
                    value_477 = value_476
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_478)
                _stmt_stack[-1].append(value_479)
                _roots.operands[0].append(value_479)
                return value_479
            except (_Return, _Thrown) as _stmt_error:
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
                value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_480)
                return value_480
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_10597____a0a1b30020 = False
def fn_resource_0_mjs_t2p_fn_10597____a0a1b30020(state, local_t2p_l1181_a60fc97425_0, local_t2p_l1182_251035fd7c_1, local_t2p_l1183_8fe28f77ba_2, local_t2p_l1184_b10d0301a2_3, local_t2p_l1185_7b73861719_4, local_t2p_l1186_950a6d2e5f_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_10597____a0a1b30020"
    global _linked_fn_resource_0_mjs_t2p_fn_10597____a0a1b30020, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_10597____a0a1b30020:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_10597____a0a1b30020 = True
    with state._heap.frame(state, (local_t2p_l1181_a60fc97425_0, local_t2p_l1182_251035fd7c_1, local_t2p_l1183_8fe28f77ba_2, local_t2p_l1184_b10d0301a2_3, local_t2p_l1185_7b73861719_4, local_t2p_l1186_950a6d2e5f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1183_8fe28f77ba_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("listeners")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1187_2a81d63ded_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1187_2a81d63ded_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1187_2a81d63ded_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "delete"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1188_6e0034f751_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1188_6e0034f751_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1187_2a81d63ded_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1188_6e0034f751_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l1189_3bb59b895a_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1189_3bb59b895a_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l1189_3bb59b895a_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1187_2a81d63ded_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1188_6e0034f751_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = local_t2p_l1182_251035fd7c_1.get()
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l1190_7168b3a1f4_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l1190_7168b3a1f4_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_28, value_30, value_32, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_10524____c37119fba5 = False
def fn_resource_0_mjs_t2p_call_10524____c37119fba5(state, local_t2p_l1213_2ffbcadcdd_0, local_t2p_l1214_d0c12f42cc_1, local_t2p_l1215_3a5ab4ce02_2, local_t2p_l1216_857f50a0c3_3, local_t2p_l1217_1b81d688bf_4):
    "Generated function: fn_resource_0_mjs_t2p_call_10524____c37119fba5"
    global _linked_fn_resource_0_mjs_t2p_call_10524____c37119fba5, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_10524____c37119fba5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_10524____c37119fba5 = True
    with state._heap.frame(state, (local_t2p_l1213_2ffbcadcdd_0, local_t2p_l1214_d0c12f42cc_1, local_t2p_l1215_3a5ab4ce02_2, local_t2p_l1216_857f50a0c3_3, local_t2p_l1217_1b81d688bf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1213_2ffbcadcdd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1214_d0c12f42cc_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1215_3a5ab4ce02_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1216_857f50a0c3_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1217_1b81d688bf_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1217_1b81d688bf_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_method_10524____89df33aa00(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_call_10822____d00d493b61 = False
def fn_resource_0_mjs_t2p_call_10822____d00d493b61(state, local_t2p_l1297_92a6578337_0, local_t2p_l1298_908198bfe8_1, local_t2p_l1299_edf5fcfe9a_2, local_t2p_l1300_e1827f414e_3, local_t2p_l1301_92099740ff_4):
    "Generated function: fn_resource_0_mjs_t2p_call_10822____d00d493b61"
    global _linked_fn_resource_0_mjs_t2p_call_10822____d00d493b61, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_10822____d00d493b61:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_10822____d00d493b61 = True
    with state._heap.frame(state, (local_t2p_l1297_92a6578337_0, local_t2p_l1298_908198bfe8_1, local_t2p_l1299_edf5fcfe9a_2, local_t2p_l1300_e1827f414e_3, local_t2p_l1301_92099740ff_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1297_92a6578337_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1298_908198bfe8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1299_edf5fcfe9a_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1300_e1827f414e_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1301_92099740ff_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_10822____53016a84d7(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_11190____f07211e29a = False
def fn_resource_0_mjs_t2p_call_11190____f07211e29a(state, local_t2p_l1355_cc238665f7_0, local_t2p_l1356_f950d85c5f_1, local_t2p_l1357_64ca0be185_2, local_t2p_l1358_38189c236d_3, local_t2p_l1359_dba9e304f4_4):
    "Generated function: fn_resource_0_mjs_t2p_call_11190____f07211e29a"
    global _linked_fn_resource_0_mjs_t2p_call_11190____f07211e29a, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_11190____f07211e29a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_11190____f07211e29a = True
    with state._heap.frame(state, (local_t2p_l1355_cc238665f7_0, local_t2p_l1356_f950d85c5f_1, local_t2p_l1357_64ca0be185_2, local_t2p_l1358_38189c236d_3, local_t2p_l1359_dba9e304f4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1355_cc238665f7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1356_f950d85c5f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1357_64ca0be185_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1358_38189c236d_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1359_dba9e304f4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1359_dba9e304f4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1359_dba9e304f4_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_11190____218ede6d8d(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_12634____aed3d67d8f = False
def fn_resource_0_mjs_t2p_method_12634____aed3d67d8f(state, local_t2p_l1571_b53a56d587_0, local_t2p_l1572_4daf635c62_1, local_t2p_l1573_d074ebd4a5_2, local_t2p_l1574_538c9becae_3, local_t2p_l1575_20a0f2bf0e_4, local_t2p_l1576_0335a5efcf_5):
    "Generated function: fn_resource_0_mjs_t2p_method_12634____aed3d67d8f"
    global _linked_fn_resource_0_mjs_t2p_method_12634____aed3d67d8f, unit_2a4ff9200202, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_12634____aed3d67d8f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_12634____aed3d67d8f = True
    with state._heap.frame(state, (local_t2p_l1571_b53a56d587_0, local_t2p_l1572_4daf635c62_1, local_t2p_l1573_d074ebd4a5_2, local_t2p_l1574_538c9becae_3, local_t2p_l1575_20a0f2bf0e_4, local_t2p_l1576_0335a5efcf_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1576_0335a5efcf_5.get()
                        local_t2p_l1577_59efa7a20f_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1577_59efa7a20f_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "version"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        local_t2p_l1578_7ac6d9586f_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1578_7ac6d9586f_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l1577_59efa7a20f_7
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l1578_7ac6d9586f_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_13, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l1579_8206e46504_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l1579_8206e46504_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l1579_8206e46504_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = 1.0
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l1580_1909955480_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l1580_1909955480_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1577_59efa7a20f_7
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1578_7ac6d9586f_10
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l1580_1909955480_23
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(True)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_26, value_28, value_30, value_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = local_t2p_l1580_1909955480_23
                            value_34 = value_33
                        value_35 = _roots.keep(value_34)
                    value_36 = _roots.keep(value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_37 = _Vector([], 0)
                                local_t2p_l1581_2d87df055c_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = _roots.keep(local_t2p_l1581_2d87df055c_37)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l1574_538c9becae_3.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("mutateListeners")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_40, value_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l1581_2d87df055c_37)
                            value_48 = value_47
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l1582_c8f5bd2fef_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l1582_c8f5bd2fef_52.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(0.0)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_55, value_56)
                        local_t2p_l1583_a645ce4491_57 = value_57
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_59 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_61 = local_t2p_l1583_a645ce4491_57
                                            value_62 = value_61 >= 0.0
                                            value_63 = value_62
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_63:
                                            break
                                        try:
                                            def value_64():
                                                nonlocal local_t2p_l1583_a645ce4491_57
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l1582_c8f5bd2fef_52.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l1583_a645ce4491_57
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_66, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        local_t2p_l1584_dc044e874b_69 = value_69
                                                        _roots.scopes[-1].append(local_t2p_l1584_dc044e874b_69)
                                                    with _roots.heap.statement_context:
                                                        value_71 = local_t2p_l1584_dc044e874b_69
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_75 = local_t2p_l1575_20a0f2bf0e_4.get()
                                                                value_76 = _Cell(value_75)
                                                                value_77 = _Vector([value_76], 1)
                                                                local_t2p_l1585_321631bf4c_77 = _roots.bind(_Cell(value_77))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_79 = _roots.keep(local_t2p_l1585_321631bf4c_77)
                                                            value_80 = value_79
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = _Cell(True)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_72, value_74, value_81, value_82, value_83)
                                                        _stmt_stack[-1].append(value_84)
                                            value_64()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_85():
                                                nonlocal local_t2p_l1583_a645ce4491_57
                                                _stmt_stack.append([])
                                                try:
                                                    value_86 = local_t2p_l1582_c8f5bd2fef_52.get()
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l1583_a645ce4491_57
                                                    value_89 = value_88 + 1.0
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_87, value_90)
                                                    local_t2p_l1583_a645ce4491_57 = value_91
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_85()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_60:
                                if value_60.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1586_768e866e13_91 = _roots.bind(_Cell(value_60.value))
                                        with _roots.heap.statement_context:
                                            value_93 = None
                                            try:
                                                try:
                                                    def value_95():
                                                        nonlocal local_t2p_l1583_a645ce4491_57
                                                        with _roots.heap.statement_context:
                                                            value_96 = local_t2p_l1582_c8f5bd2fef_52.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _Cell(value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_97)
                                                    value_95()
                                                except _Thrown as value_94:
                                                    if value_94.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1587_003c71ccc2_98 = _roots.bind(_Cell(value_94.value))
                                                    else:
                                                        raise
                                            except BaseException as value_94:
                                                value_93 = value_94
                                            if not isinstance(value_93, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_93):
                                                        pass
                                                except BaseException as value_94:
                                                    value_93 = value_94
                                            if value_93 is not None:
                                                raise value_93
                                        _stmt_stack.append([])
                                        try:
                                            value_100 = local_t2p_l1586_768e866e13_91.get()
                                            _stmt_stack[-1].append(value_100)
                                            raise _Thrown("_exception_1aae260824799b", value_100, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_60:
                            value_59 = value_60
                        if not isinstance(value_59, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_59):
                                    _stmt_stack.append([])
                                    try:
                                        value_101 = local_t2p_l1582_c8f5bd2fef_52.get()
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_102)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_60:
                                value_59 = value_60
                        if value_59 is not None:
                            raise value_59
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l1574_538c9becae_3.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("dirty")
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_105, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l1588_00f54d98b5_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l1588_00f54d98b5_107)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l1588_00f54d98b5_107
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = "add"
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_111,))
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_110, value_113)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l1589_cb5f17c588_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l1589_cb5f17c588_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l1588_00f54d98b5_107
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l1589_cb5f17c588_114
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_117, value_119)
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l1590_bf43ab69f7_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l1590_bf43ab69f7_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = local_t2p_l1590_bf43ab69f7_120
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l1588_00f54d98b5_107
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l1589_cb5f17c588_114
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    with _roots.heap.scope_context:
                        try:
                            value_128 = local_t2p_l1576_0335a5efcf_5.get()
                            value_129 = _Cell(value_128)
                            value_130 = _Vector([value_129], 1)
                            local_t2p_l1591_6a01b3a610_130 = _roots.bind(_Cell(value_130))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = _roots.keep(local_t2p_l1591_6a01b3a610_130)
                        value_133 = value_132
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_123, value_125, value_127, value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = value_135
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l1574_538c9becae_3.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("flushScheduled")
                _stmt_stack[-1].append(value_139)
                value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_138, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_141)
                value_143 = not (value_142)
                value_144 = value_143
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_144,))
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_146)
                if value_147:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_148 = local_t2p_l1574_538c9becae_3.get()
                                local_t2p_l1592_e56ce52d78_148 = value_148
                                _roots.scopes[-1].append(local_t2p_l1592_e56ce52d78_148)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_150 = "flushScheduled"
                                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_150,))
                                local_t2p_l1593_28a1848bf9_151 = value_151
                                _roots.scopes[-1].append(local_t2p_l1593_28a1848bf9_151)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_153 = True
                                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_153,))
                                    local_t2p_l1594_3dcc330c67_154 = value_154
                                    _roots.scopes[-1].append(local_t2p_l1594_3dcc330c67_154)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_156 = local_t2p_l1592_e56ce52d78_148
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = local_t2p_l1593_28a1848bf9_151
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l1594_3dcc330c67_154
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(True)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_157, value_159, value_161, value_162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_164 = local_t2p_l1594_3dcc330c67_154
                                value_165 = value_164
                            value_166 = _roots.keep(value_165)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_167 = _Cell("queueMicrotask")
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(True)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_167, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_173 = _Cell("")
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(0.0)
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell("()=>{this.flush()}")
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(False)
                                _stmt_stack[-1].append(value_176)
                                value_177 = _Cell(True)
                                _stmt_stack[-1].append(value_177)
                                value_178 = local_t2p_l1571_b53a56d587_0.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l1574_538c9becae_3.get()
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                def value_182(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_12802____2485aaa007(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_183 = capture0.get()
                                        value_184 = _Cell(value_183)
                                        value_185 = capture1.get()
                                        value_186 = _storage._copy_1aae260824799b(value_185, True)
                                        value_187 = _Cell(value_186)
                                        return value_182(value_184, value_187)
                                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_12802____2485aaa007, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_12802____2485aaa007), (state, capture0, capture1,))
                                value_188 = _roots.keep(value_182(value_179, value_181))
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_173, value_174, value_175, value_176, value_177, value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _roots.keep(_Vector([value_191], 1))
                                local_t2p_l1595_1da9b876fe_192 = _roots.bind(_Cell(value_192))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_194 = _roots.keep(local_t2p_l1595_1da9b876fe_192)
                            value_195 = value_194
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("queueMicrotask")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(True)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_170, value_172, value_196, value_197, value_198)
                        _stmt_stack[-1].append(value_199)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_200)
                raise _Return(value_200)
            except (_Return, _Thrown) as _stmt_error:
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
